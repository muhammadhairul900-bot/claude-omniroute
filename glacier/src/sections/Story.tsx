import { useEffect, useRef } from 'react'
import { story } from '../content'
import { watchReveals } from '../lib/reveals'

export default function Story() {
  const ref = useRef<HTMLElement>(null)
  useEffect(() => watchReveals(ref.current!), [])
  const [first, second] = story.title
  return (
    <section ref={ref} className="section story" aria-labelledby="story-title">
      <p className="eyebrow" data-reveal>{story.eyebrow}</p>
      <h2 id="story-title" className="h2" data-reveal style={{ ['--i' as string]: 1 }}>
        {first}
        <br />
        <em className="serif accent">{second}</em>
      </h2>
      <p className="lede" data-reveal style={{ ['--i' as string]: 2 }}>{story.body}</p>
      <dl className="facts">
        {story.facts.map((f, i) => (
          <div key={f.k} className="fact" data-reveal style={{ ['--i' as string]: i + 3 }}>
            <dt className="label">{f.k}</dt>
            <dd>{f.v}</dd>
          </div>
        ))}
      </dl>
    </section>
  )
}
