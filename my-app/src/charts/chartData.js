export const money = (cents) => new Intl.NumberFormat('en-US', {
  style: 'currency', currency: 'USD',
}).format(cents / 100)

export function incomeBins(records = []) {
  const days = new Map()
  for (const record of Array.isArray(records) ? records : []) {
    const { date, net_cents: amount } = record || {}
    if (typeof date !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(date) ||
        Number.isNaN(Date.parse(`${date}T00:00:00Z`)) ||
        new Date(`${date}T00:00:00Z`).toISOString().slice(0, 10) !== date ||
        !Number.isSafeInteger(amount) || amount < 0) continue
    days.set(date, (days.get(date) || 0) + amount)
  }
  return [...days].sort(([a], [b]) => a.localeCompare(b)).map(([date, total]) => ({ date, total }))
}

export function monthlyExpenses(records = []) {
  const months = new Map()
  for (const record of Array.isArray(records) ? records : []) {
    const { date, category, amount_cents: amount } = record || {}
    if (typeof date !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(date) ||
        Number.isNaN(Date.parse(`${date}T00:00:00Z`)) ||
        new Date(`${date}T00:00:00Z`).toISOString().slice(0, 10) !== date ||
        typeof category !== 'string' || !category.trim() ||
        !Number.isSafeInteger(amount) || amount < 0) continue
    const month = date.slice(0, 7)
    if (!months.has(month)) months.set(month, new Map())
    const categories = months.get(month)
    const name = category.trim()
    categories.set(name, (categories.get(name) || 0) + amount)
  }
  return [...months].sort(([a], [b]) => a.localeCompare(b)).map(([month, categories]) => ({
    month,
    categories,
    total: [...categories.values()].reduce((sum, amount) => sum + amount, 0),
  }))
}