import { useEffect, useRef, useState } from 'react'
import { process } from '../content'
import { clamp, drive, easeOutCubic, range } from '../lib/scroll'

// 0.06–0.92  the four legs draw one after another, a quarter of the window each
// legs 2–3   the timer counts the minutes over the coals (bake and baste)
const WINDOW: [number, number] = [0.06, 0.92]

// Each leg is a cubic curve, written once in landscape coordinates. On phones the whole drawing is
// mirrored across the diagonal (x and y swapped) so the line runs down the screen instead of across.
type Pt = [number, number]
const START: Pt = [40, 380]
const STOPS: Pt[] = [[190, 300], [490, 150], [790, 330], [1090, 170]]
const CURVES: [Pt, Pt, Pt, Pt][] = [
  [START, [100, 380], [130, 300], STOPS[0]],
  [STOPS[0], [320, 300], [360, 150], STOPS[1]],
  [STOPS[1], [620, 150], [660, 330], STOPS[2]],
  [STOPS[2], [920, 330], [960, 170], STOPS[3]],
]
const orient = (pt: Pt, tall: boolean): Pt => (tall ? [pt[1], pt[0]] : pt)
const pathD = (c: [Pt, Pt, Pt, Pt], tall: boolean) => {
  const [a, b, cc, d] = c.map((pt) => orient(pt, tall))
  return `M${a[0]} ${a[1]} C ${b[0]} ${b[1]}, ${cc[0]} ${cc[1]}, ${d[0]} ${d[1]}`
}
const LEGS = CURVES

// Phones, and tablets held upright: the screen is taller than wide, so the line runs down it.
function useTall() {
  const query = '(max-width: 640px), (orientation: portrait) and (max-width: 1024px)'
  const [tall, setTall] = useState(() => matchMedia(query).matches)
  useEffect(() => {
    const mq = matchMedia(query)
    const on = () => setTall(mq.matches)
    mq.addEventListener('change', on)
    return () => mq.removeEventListener('change', on)
  }, [])
  return tall
}

const mmss = (s: number) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`

export default function Process() {
  const stage = useRef<HTMLElement>(null)
  const legs = useRef<(SVGPathElement | null)[]>([])
  const nodes = useRef<(SVGGElement | null)[]>([])
  const rider = useRef<SVGGElement>(null)
  const timer = useRef<HTMLSpanElement>(null)
  const bars = useRef<(HTMLSpanElement | null)[]>([])
  const [step, setStep] = useState(0)
  const tall = useTall()

  useEffect(() => {
    let current = -1
    const lengths = legs.current.map((p) => p!.getTotalLength())
    return drive(stage.current!, (p) => {
      const u = range(p, ...WINDOW) * LEGS.length
      const active = clamp(Math.floor(u), 0, LEGS.length - 1)
      legs.current.forEach((path, i) => {
        const k = easeOutCubic(clamp(u - i))
        path!.style.strokeDashoffset = String(1 - k)
        nodes.current[i]!.classList.toggle('is-lit', k > 0.98)
        bars.current[i]!.style.transform = `scaleX(${k})`
        if (i === active) {
          const pt = path!.getPointAtLength(lengths[i] * k)
          rider.current!.setAttribute('transform', `translate(${pt.x} ${pt.y})`)
        }
      })
      const t = easeOutCubic(clamp((u - 1) / 2)) * process.minutesOnCoals * 60
      timer.current!.textContent = mmss(t)
      // The caption names the stop the rider is nearest, so it changes as each point lights up.
      const nearest = clamp(Math.round(u) - 1, 0, LEGS.length - 1)
      if (nearest !== current) {
        current = nearest
        setStep(nearest)
      }
    })
  }, [tall])

  const s = process.steps[step]
  return (
    <section ref={stage} className="stage process" style={{ height: '400svh' }} aria-labelledby="process-title">
      <div className="stage__pin process__pin">
        <header className="process__head">
          <p className="eyebrow">{process.eyebrow}</p>
          <h2 id="process-title" className="h2">{process.title}</h2>
        </header>

        <p className="readout" aria-hidden="true">
          {process.readoutLabel} <span ref={timer} className="tabular">00:00</span>
        </p>

        <svg className={tall ? 'process__svg is-tall' : 'process__svg'} viewBox={tall ? '0 0 760 1130' : '0 0 1130 460'} role="img" aria-label="Garis empat langkah: perap, bakar, siram percik, hidang.">
          <g fill="none" stroke="#f3e9dc" strokeOpacity="0.12" strokeWidth="1.5" strokeDasharray="3 7">
            {LEGS.map((c, i) => <path key={i} d={pathD(c, tall)} />)}
          </g>
          <g fill="none" strokeWidth={tall ? 4 : 2.5} strokeLinecap="round">
            {LEGS.map((c, i) => (
              <path
                key={i}
                ref={(el) => { legs.current[i] = el }}
                d={pathD(c, tall)}
                pathLength={1}
                strokeDasharray="1 1"
                strokeDashoffset={1}
                stroke={i === 0 ? '#f3e9dc' : 'var(--accent)'}
              />
            ))}
          </g>
          {STOPS.map((stop, i) => {
            const [x, y] = orient(stop, tall)
            return (
            <g key={i} ref={(el) => { nodes.current[i] = el }} className="node" transform={`translate(${x} ${y})`}>
              <circle r={tall ? 22 : 15} className="node__ring" />
              <circle r={tall ? 8 : 5} className="node__dot" />
              <text
                x={tall ? 44 : 0}
                y={tall ? 0 : i % 2 ? -32 : 44}
                dominantBaseline={tall ? 'middle' : undefined}
                textAnchor={tall ? 'start' : 'middle'}
                className="node__label"
              >
                {process.steps[i].n} · {process.steps[i].title}
              </text>
            </g>
            )
          })}
          <g ref={rider} transform={`translate(${orient(START, tall).join(' ')})`}>
            <circle r={tall ? 20 : 13} fill="var(--accent)" opacity="0.28" />
            <circle r={tall ? 8 : 5} fill="#fff" />
          </g>
        </svg>

        <div className="process__step">
          <div className="steps-bars" aria-hidden="true">
            {LEGS.map((_, i) => (
              <span key={i} className="steps-bar"><span ref={(el) => { bars.current[i] = el }} /></span>
            ))}
          </div>
          <div aria-live="polite">
            <p className="label">{s.n} / 04</p>
            <h3 className="h3">{s.title}</h3>
            <p className="body">{s.body}</p>
          </div>
        </div>
      </div>
    </section>
  )
}
