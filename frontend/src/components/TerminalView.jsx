import { useEffect, useRef } from 'react'

function TerminalView({ lines, onClear }) {
  const bodyRef = useRef(null)

  useEffect(() => {
    if (bodyRef.current) {
      bodyRef.current.scrollTop = bodyRef.current.scrollHeight
    }
  }, [lines])

  return (
    <div className="fade-in">
      <div className="page-header">
        <div>
          <h2>Terminal</h2>
          <p>Live-Ausgabe aller laufenden Tools</p>
        </div>
        <button className="btn btn-ghost" onClick={onClear}>
          🧹 Terminal leeren
        </button>
      </div>

      <div className="terminal">
        <div className="terminal-header">
          <div className="dots">
            <span className="dot r"></span>
            <span className="dot y"></span>
            <span className="dot g"></span>
          </div>
          <span>whitehack@server ~ {lines.length} Zeilen</span>
        </div>
        <div className="terminal-body" ref={bodyRef}>
          {lines.length === 0 ? (
            <div style={{ color: 'var(--text-dim)', padding: '40px 0', textAlign: 'center' }}>
              Warte auf Scan-Ausgaben...<span className="terminal-cursor"></span>
            </div>
          ) : (
            <>
              {lines.map((line, i) => (
                <div key={i} className={`terminal-line ${line.level || 'info'}`}>
                  <span style={{ color: 'var(--text-dim)' }}>[{line.timestamp}]</span>{' '}
                  <span style={{ color: 'var(--cyan)', fontWeight: 600 }}>[{line.tool}]</span>{' '}
                  {line.message}
                </div>
              ))}
              <span className="terminal-cursor"></span>
            </>
          )}
        </div>
      </div>
    </div>
  )
}

export default TerminalView
