import { useEffect } from 'react'
import { MotionConfig } from 'framer-motion'
import Navbar from './components/Navbar'
import Hero from './components/Hero'
import Story from './sections/Story'
import Process from './sections/Process'
import Menu from './sections/Menu'
import Visit from './sections/Visit'
import Closing from './sections/Closing'
import { startScroll } from './lib/scroll'
import './index.css'

function App() {
  useEffect(() => startScroll(), [])
  return (
    <MotionConfig reducedMotion="user">
      <div className="w-full min-h-screen">
        <Navbar />
        <main>
          <Hero />
          <Story />
          <Process />
          <Menu />
          <Visit />
        </main>
        <Closing />
      </div>
    </MotionConfig>
  )
}

export default App
