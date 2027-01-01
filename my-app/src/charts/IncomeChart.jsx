import { incomeBins, money } from './chartData'
import './charts.css'

export default function IncomeChart({ records = [] }) {
  const bins = incomeBins(records)
  const maxAmount = Math.max(1, ...bins.map((bin) => bin.total))

  return (
    <figure className="finance-chart">
      <figcaption>Income by payment date</figcaption>
      {bins.length === 0 ? <p>No income data available.</p> : <>
        <p>Net income received on each payment date.</p>
        <div className="finance-chart__scroll" aria-hidden="true">
          <div className="finance-chart__plot">
            {bins.map((bin) => <div className="finance-chart__column" key={bin.date}>
              <span>{money(bin.total)}</span>
              <div className="finance-chart__bar" style={{ height: `${bin.total / maxAmount * 100}%` }} />
              <small>{bin.date}</small>
            </div>)}
          </div>
        </div>
        <table className="finance-chart__table">
          <caption>Income by payment date data</caption>
          <thead><tr><th scope="col">Payment date</th><th scope="col">Net income</th></tr></thead>
          <tbody>{bins.map((bin) => <tr key={bin.date}>
            <th scope="row">{bin.date}</th><td>{money(bin.total)}</td>
          </tr>)}</tbody>
        </table>
      </>}
    </figure>
  )
}