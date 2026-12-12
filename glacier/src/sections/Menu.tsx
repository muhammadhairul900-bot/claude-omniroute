import { useEffect, useRef } from 'react'
import { menu } from '../content'
import { watchReveals } from '../lib/reveals'

export default function Menu() {
  const ref = useRef<HTMLElement>(null)
  useEffect(() => watchReveals(ref.current!), [])
  return (
    <section ref={ref} id="menu" className="section" aria-labelledby="menu-title">
      <div className="section__head">
        <p className="eyebrow" data-reveal>{menu.eyebrow}</p>
        <h2 id="menu-title" className="h2" data-reveal style={{ ['--i' as string]: 1 }}>{menu.title}</h2>
      </div>
      <ul className="menu-grid">
        {menu.items.map((item, i) => (
          <li key={item.name + item.size} className="card" data-reveal style={{ ['--i' as string]: i }}>
            <p className="label">{item.size}</p>
            <h3 className="h3">{item.name}</h3>
            <p className="body">{item.desc}</p>
            <p className="price tabular">{item.price}</p>
          </li>
        ))}
      </ul>
      {menu.note && <p className="note" data-reveal>{menu.note}</p>}
    </section>
  )
}
