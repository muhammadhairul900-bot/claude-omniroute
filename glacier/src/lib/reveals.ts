/** Watches [data-reveal] inside root; the first time one is seen it gets .is-in. Returns stop(). */
export function watchReveals(root: HTMLElement) {
  if (!('IntersectionObserver' in window)) {
    root.querySelectorAll('[data-reveal]').forEach((el) => el.classList.add('is-in'))
    return () => {}
  }
  const io = new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue
        e.target.classList.add('is-in')
        io.unobserve(e.target)
      }
    },
    { rootMargin: '0px 0px -10% 0px' },
  )
  root.querySelectorAll('[data-reveal]:not(.is-in)').forEach((el) => io.observe(el))
  return () => io.disconnect()
}

/** Sizes a single-line wordmark to span its container exactly, at every width. */
export function fitText(el: HTMLElement) {
  const parent = el.parentElement!
  const PROBE = 100
  const fit = () => {
    el.style.fontSize = `${PROBE}px`
    const cs = getComputedStyle(parent)
    const available = parent.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)
    const natural = el.offsetWidth
    if (natural > 0) el.style.fontSize = `${(PROBE * available) / natural}px`
  }
  fit()
  document.fonts?.ready.then(fit)
  const ro = new ResizeObserver(fit)
  ro.observe(parent)
  return () => ro.disconnect()
}
