// One requestAnimationFrame loop for the whole page: Lenis advances first, then each scroll-driven
// section reads its own progress and writes styles straight onto its elements.
import Lenis from 'lenis'

export const clamp = (v: number, min = 0, max = 1) => Math.min(max, Math.max(min, v))
/** Where v sits between a and b, clamped to 0–1. */
export const range = (v: number, a: number, b: number) => clamp((v - a) / (b - a))
export const easeOutCubic = (t: number) => 1 - (1 - t) ** 3

type Frame = (time: number) => void
const subscribers = new Set<Frame>()
let lenis: Lenis | null = null

export function startScroll() {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches
  if (!reduced) lenis = new Lenis({ lerp: 0.09, smoothWheel: true, wheelMultiplier: 0.9 })
  let raf = 0
  const loop = (time: number) => {
    lenis?.raf(time)
    subscribers.forEach((fn) => fn(time))
    raf = requestAnimationFrame(loop)
  }
  raf = requestAnimationFrame(loop)
  return () => {
    cancelAnimationFrame(raf)
    lenis?.destroy()
    lenis = null
  }
}

/** Progress through a tall section whose child is position: sticky. */
export function pinProgress(el: HTMLElement) {
  const rect = el.getBoundingClientRect()
  const vh = window.innerHeight
  return { p: clamp(-rect.top / Math.max(1, rect.height - vh)), rect, vh }
}

/** Run render(p) for one pinned section, only while it is on screen and only when p moved. */
export function drive(section: HTMLElement, render: (p: number) => void) {
  let last = -1
  const fn: Frame = () => {
    const { p, rect, vh } = pinProgress(section)
    if (rect.bottom < 0 || rect.top > vh) return
    if (Math.abs(p - last) < 0.00005) return
    last = p
    render(p)
  }
  subscribers.add(fn)
  return () => {
    subscribers.delete(fn)
  }
}

/** In-page links glide through Lenis instead of jumping. */
export function scrollToTarget(hash: string) {
  const target = document.querySelector<HTMLElement>(hash)
  if (!target) return
  if (lenis) lenis.scrollTo(target, { duration: 1.6 })
  else target.scrollIntoView()
}
