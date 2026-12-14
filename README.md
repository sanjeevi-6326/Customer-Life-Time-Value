# Customer Lifetime Value (CLV)

**Bottom line:** estimated 2-year CLV is about ₹97,700 per customer (margin based). It ranges from about ₹77,900 in Salem to ₹1,22,300 in Chennai.

![CLV by city](clv_chart.png)

## Formula
CLV = Average order value × Orders per year × Years retained × Gross margin
= ₹42,760 × 5.71 × 2 × 20% ≈ ₹97,700

## Sensitivity
| Years | 15% margin | 20% margin | 25% margin |
|---|---|---|---|
| 1 | ₹36,652 | ₹48,869 | ₹61,086 |
| 2 | ₹73,304 | ₹97,738 | ₹1,22,173 |
| 3 | ₹1,09,955 | ₹1,46,607 | ₹1,83,259 |

## How marketing could use it
- **Acquisition budget:** with a CLV to CAC target of 3:1, spend up to about ₹32,500 to win a customer. This is a ceiling, not a goal.
- **City focus:** test more acquisition spend in Chennai and Madurai first.
- **Retention:** grow repeat orders in Salem and Coimbatore with follow-up offers.

## Method and choices
Only customers who joined January to June are used, so each has a full 6 months. Six-month orders are doubled to get a yearly rate. Margin is used because revenue alone overstates value.

## Limitations
The data is simulated. The 20% margin and 2-year lifetime are assumptions. Doubling six months, which include the first order, probably overstates the yearly rate, especially as repeat orders decline over time. No discounting is applied. City groups are small (19 to 23 customers).

## What I would do differently next time
Use several years of data, real margins and a churn-based lifetime.

## Run
`python build_db.py && python clv.py`
