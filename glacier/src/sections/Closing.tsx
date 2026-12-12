import { useEffect, useRef } from 'react'
import { footer } from '../content'
import { fitText } from '../lib/reveals'

export default function Closing() {
  const word = useRef<HTMLSpanElement>(null)
  useEffect(() => fitText(word.current!), [])
  return (
    <footer className="closing">
      <p className="closing__line">{footer.line}</p>
      <div className="closing__fit">
        <span ref={word} className="wordmark" aria-hidden="true">{footer.wordmark}</span>
      </div>
      <p className="label closing__copy">{footer.copyright}</p>
    </footer>
  )
}
