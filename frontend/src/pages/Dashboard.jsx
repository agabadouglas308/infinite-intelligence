import { useEffect, useState } from 'react'
import api from '../services/api'

function Dashboard() {
  const [backendStatus, setBackendStatus] = useState('checking')
  const [summary, setSummary] = useState({
    agents: 0,
    pending_approvals: 0,
    audit_events: 0,
  })
  const [error, setError] = useState('')

  useEffect(() => {
    const loadDashboard = async () => {
      try {
        const healthResponse = await api.get('/health')

        if (healthResponse.data.status === 'healthy') {
          setBackendStatus('online')
        } else {
          setBackendStatus('error')
        }

        const summaryResponse = await api.get('/dashboard/summary')

        setSummary({
          agents: summaryResponse.data.agents,
          pending_approvals: summaryResponse.data.pending_approvals,
          audit_events: summaryResponse.data.audit_events,
        })
      } catch (err) {
        setBackendStatus('offline')

        setError(
          err.response?.data?.detail ||
          'Unable to load dashboard data.'
        )
      }
    }

    loadDashboard()
  }, [])

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-white">
          Governance Dashboard
        </h1>

        <p className="mt-2 text-slate-400">
          Monitor AI agents, approvals, executions, and governance activity.
        </p>
      </div>

      <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
        <p className="text-sm text-slate-400">
          Backend Status
        </p>

        <div className="mt-3 flex items-center gap-2">
          <span
            className={`h-3 w-3 rounded-full ${
              backendStatus === 'online'
                ? 'bg-emerald-400'
                : backendStatus === 'checking'
                  ? 'bg-yellow-400'
                  : 'bg-red-400'
            }`}
          />

          <span className="font-medium text-white">
            {backendStatus === 'online'
              ? 'Online'
              : backendStatus === 'checking'
                ? 'Checking...'
                : 'Offline'}
          </span>
        </div>
      </div>

      {error && (
        <div className="rounded-xl border border-red-800 bg-red-950 p-4 text-red-300">
          {error}
        </div>
      )}

      <div className="grid gap-4 md:grid-cols-3">
        <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
          <p className="text-sm text-slate-400">
            Agents
          </p>

          <p className="mt-2 text-3xl font-bold text-white">
            {summary.agents}
          </p>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
          <p className="text-sm text-slate-400">
            Pending Approvals
          </p>

          <p className="mt-2 text-3xl font-bold text-white">
            {summary.pending_approvals}
          </p>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
          <p className="text-sm text-slate-400">
            Audit Events
          </p>

          <p className="mt-2 text-3xl font-bold text-white">
            {summary.audit_events}
          </p>
        </div>
      </div>
    </div>
  )
}

export default Dashboard