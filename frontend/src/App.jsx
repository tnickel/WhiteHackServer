import { useState, useEffect, useRef, useCallback } from 'react'
import Sidebar from './components/Sidebar'
import Dashboard from './components/Dashboard'
import TargetInput from './components/TargetInput'
import TerminalView from './components/TerminalView'
import VulnerabilityMatrix from './components/VulnerabilityMatrix'
import BruteForce from './components/BruteForce'
import Report from './components/Report'
import { API_URL, WS_URL } from './config'

function App() {
  const [activePage, setActivePage] = useState('dashboard')
  const [jobs, setJobs] = useState({})
  const [terminalLines, setTerminalLines] = useState([])
  const [stats, setStats] = useState({
    total_scans: 0, running: 0, completed: 0, failed: 0,
    total_vulns: 0, total_ports: 0, total_credentials: 0,
  })
  const [mockMode, setMockMode] = useState(true)
  const [connected, setConnected] = useState(false)
  const wsRef = useRef(null)
  const reconnectTimer = useRef(null)

  const connectWebSocket = useCallback(() => {
    if (wsRef.current?.readyState === WebSocket.OPEN) return

    const ws = new WebSocket(WS_URL)

    ws.onopen = () => {
      setConnected(true)
      console.log('[WS] Connected')
    }

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data)

      switch (data.type) {
        case 'init':
          setJobs(data.jobs || {})
          setMockMode(data.mock_mode)
          break

        case 'job_created':
        case 'job_update':
          setJobs(prev => ({ ...prev, [data.job.job_id]: data.job }))
          break

        case 'terminal':
          setTerminalLines(prev => [...prev.slice(-500), data.message])
          break
      }
    }

    ws.onclose = () => {
      setConnected(false)
      reconnectTimer.current = setTimeout(connectWebSocket, 3000)
    }

    ws.onerror = () => ws.close()
    wsRef.current = ws
  }, [])

  useEffect(() => {
    connectWebSocket()
    return () => {
      clearTimeout(reconnectTimer.current)
      wsRef.current?.close()
    }
  }, [connectWebSocket])

  // Stats aus Jobs berechnen
  useEffect(() => {
    const jobList = Object.values(jobs)
    setStats({
      total_scans: jobList.length,
      running: jobList.filter(j => j.status === 'running').length,
      completed: jobList.filter(j => j.status === 'completed').length,
      failed: jobList.filter(j => j.status === 'failed').length,
      total_vulns: jobList.reduce((sum, j) => sum + (j.vulnerabilities?.length || 0), 0),
      total_ports: jobList.reduce((sum, j) => sum + (j.ports?.length || 0), 0),
      total_credentials: jobList.reduce((sum, j) => sum + (j.brute_force_results?.length || 0), 0),
    })
  }, [jobs])

  const startScan = async (scanRequest) => {
    try {
      const res = await fetch(`${API_URL}/api/scan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(scanRequest),
      })
      return await res.json()
    } catch (err) {
      console.error('Scan start failed:', err)
      return null
    }
  }

  const cancelJob = async (jobId) => {
    try {
      await fetch(`${API_URL}/api/jobs/${jobId}`, { method: 'DELETE' })
    } catch (err) {
      console.error('Cancel failed:', err)
    }
  }

  const clearJobs = async () => {
    try {
      await fetch(`${API_URL}/api/jobs`, { method: 'DELETE' })
      // Entferne abgeschlossene Jobs lokal
      setJobs(prev => {
        const filtered = {}
        for (const [id, job] of Object.entries(prev)) {
          if (job.status === 'running' || job.status === 'pending') {
            filtered[id] = job
          }
        }
        return filtered
      })
    } catch (err) {
      console.error('Clear failed:', err)
    }
  }

  const allVulns = Object.values(jobs).flatMap(j => j.vulnerabilities || [])
  const allCredentials = Object.values(jobs).flatMap(j => j.brute_force_results || [])
  const allPorts = Object.values(jobs).flatMap(j => j.ports || [])

  const renderPage = () => {
    switch (activePage) {
      case 'dashboard':
        return <Dashboard stats={stats} jobs={jobs} onCancelJob={cancelJob}
                 onClearJobs={clearJobs} connected={connected} />
      case 'scan':
        return <TargetInput onStartScan={startScan} />
      case 'terminal':
        return <TerminalView lines={terminalLines}
                 onClear={() => setTerminalLines([])} />
      case 'vulns':
        return <VulnerabilityMatrix vulnerabilities={allVulns} />
      case 'bruteforce':
        return <BruteForce onStartScan={startScan} credentials={allCredentials} />
      case 'report':
        return <Report jobs={jobs} allVulns={allVulns}
                 allPorts={allPorts} allCredentials={allCredentials} />
      default:
        return <Dashboard stats={stats} jobs={jobs} />
    }
  }

  return (
    <div className="app-layout">
      <Sidebar activePage={activePage} onNavigate={setActivePage}
               mockMode={mockMode} connected={connected} />
      <div className="main-content">
        <div className="page-container">
          {renderPage()}
        </div>
      </div>
    </div>
  )
}

export default App
