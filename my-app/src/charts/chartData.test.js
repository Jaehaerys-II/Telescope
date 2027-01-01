import { strict as assert } from 'node:assert'
import { test } from 'node:test'
import { incomeBins, monthlyExpenses } from './chartData.js'

test('income groups net payments by valid date in chronological order', () => {
  assert.deepEqual(incomeBins([
    { date: '2025-02-01', net_cents: 100 }, { date: '2025-01-01', net_cents: 50 },
    { date: '2025-02-01', net_cents: 25 }, { date: '2025-02-30', net_cents: 100 },
    { date: '2025-01-01', net_cents: -1 }, {},
  ]), [{ date: '2025-01-01', total: 50 }, { date: '2025-02-01', total: 125 }])
  assert.deepEqual(incomeBins(null), [])
})

test('expenses aggregate and sort months and categories while rejecting invalid records', () => {
  const result = monthlyExpenses([
    { date: '2025-02-01', category: 'food', amount_cents: 50 },
    { date: '2025-01-31', category: 'rent', amount_cents: 100 },
    { date: '2025-02-02', category: 'food', amount_cents: 25 },
    { date: '2025-02-30', category: 'food', amount_cents: 999 },
    { date: '2025-01-01', category: '', amount_cents: 1 },
    { date: '2025-01-01', category: 'rent', amount_cents: -1 },
  ])
  assert.deepEqual(result.map(({ month, total }) => [month, total]), [['2025-01', 100], ['2025-02', 75]])
  assert.equal(result[1].categories.get('food'), 75)
  assert.deepEqual(monthlyExpenses([]), [])
})