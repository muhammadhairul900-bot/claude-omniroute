import { useEffect, useRef } from 'react'
import { visit } from '../content'
import { watchReveals } from '../lib/reveals'

export default function Visit() {
  const ref = useRef<HTMLElement>(null)
  useEffect(() => watchReveals(ref.current!), [])
  return (
    <section ref={ref} className="section" aria-labelledby="visit-title">
      <div className="section__head">
        <p className="eyebrow" data-reveal>{visit.eyebrow}</p>
        <h2 id="visit-title" className="h2" data-reveal style={{ ['--i' as string]: 1 }}>{visit.title}</h2>
      </div>
      <div className="visit-grid">
        <div id="waktu" className="card" data-reveal>
          <p className="label">Waktu buka</p>
          <dl className="hours">
            {visit.hours.map((h) => (
              <div key={h.d}>
                <dt>{h.d}</dt>
                <dd className="tabular">{h.t}</dd>
              </div>
            ))}
          </dl>
        </div>
        <div id="lokasi" className="card" data-reveal style={{ ['--i' as string]: 1 }}>
          <p className="label">Lokasi</p>
          <address className="address">
            {visit.address.map((l) => <span key={l}>{l}</span>)}
          </address>
          <div className="actions">
            <a className="btn btn--solid" href={visit.orderHref} target="_blank" rel="noopener noreferrer">{visit.orderLabel}</a>
            <a className="btn" href={visit.mapHref} target="_blank" rel="noopener noreferrer">Buka peta</a>
          </div>
        </div>
      </div>
    </section>
  )
}
