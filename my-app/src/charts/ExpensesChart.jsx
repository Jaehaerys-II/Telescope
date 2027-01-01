import { monthlyExpenses, money } from './chartData'
import './charts.css'

const colors = ['#315b8a', '#b05231', '#44784f', '#855297', '#9c7131', '#267d80', '#a34062', '#586577']

export default function ExpensesChart({ records = [] }) {
  const months = monthlyExpenses(records)
  const categories = [...new Set(months.flatMap((month) => [...month.categories.keys()]))].sort()
  const maxTotal = Math.max(0, ...months.map((month) => month.total))

  return (
    <figure className="finance-chart">
      <figcaption>Monthly expenses by category</figcaption>
      {months.length === 0 ? <p>No expense data available.</p> : <>
        <ul className="finance-chart__legend" aria-hidden="true">
          {categories.map((category, index) => <li key={category}>
            <span style={{ backgroundColor: colors[index % colors.length] }} />{category}
          </li>)}
        </ul>
        <div className="finance-chart__scroll" aria-hidden="true">
          <div className="finance-chart__plot" style={{ minWidth: `${months.length * 72}px` }}>
            {months.map((month) => <div className="finance-chart__column" key={month.month}>
              <span>{money(month.total)}</span>
              <div className="finance-chart__stack" style={{ height: `${maxTotal ? month.total / maxTotal * 100 : 0}%` }}>
                {categories.map((category, index) => {
                  const amount = month.categories.get(category) || 0
                  return amount > 0 && <div key={category} style={{ height: `${amount / month.total * 100}%`, backgroundColor: colors[index % colors.length] }} />
                })}
              </div>
              <small>{month.month}</small>
            </div>)}
          </div>
        </div>
        <div className="finance-chart__scroll">
          <table className="finance-chart__table">
            <caption>Monthly expense data</caption>
            <thead><tr><th scope="col">Month</th>{categories.map((category) => <th scope="col" key={category}>{category}</th>)}<th scope="col">Total</th></tr></thead>
            <tbody>{months.map((month) => <tr key={month.month}>
              <th scope="row">{month.month}</th>{categories.map((category) => <td key={category}>{money(month.categories.get(category) || 0)}</td>)}<td>{money(month.total)}</td>
            </tr>)}</tbody>
          </table>
        </div>
      </>}
    </figure>
  )
}