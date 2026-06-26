# DataLens: вычисляемые поля

## Dataset `synthesis_runs.csv`

| Поле | Формула | Назначение |
|---|---|---|
| `time_saved_pct` | `(AVG_IF([time_min], [method] = "manual") - AVG_IF([time_min], [method] = "ai")) / AVG_IF([time_min], [method] = "manual")` | Доля сэкономленного времени |
| `recall_ai_avg` | `AVG_IF([recall_pct], [method] = "ai") / 100` | Средний recall AI |
| `hallucination_rate` | `SUM_IF([hallucination_flags], [method] = "ai") / SUM_IF([themes_found], [method] = "ai")` | Доля неподтвержденных тем |
| `cost_per_hypothesis` | `SUM([cost_rub]) / SUM([hypotheses])` | Стоимость гипотезы |

## Dataset `pains.csv`

| Поле | Формула | Назначение |
|---|---|---|
| `priority_score` | `[frequency] * [severity]` | Простая оценка приоритета |
| `is_priority_quadrant` | `[frequency] >= 3 AND [severity] >= 4` | Правый верхний квадрант |

## Dataset `unit_economics.csv`

| Поле | Формула | Назначение |
|---|---|---|
| `gross_margin_ratio` | `[gross_margin_pct] / 100` | Маржа в долях |
| `cost_per_limit` | `[cost_per_interview_rub] * [interviews_limit]` | COGS лимита |

## Dataset `revenue_model.csv`

| Поле | Формула | Назначение |
|---|---|---|
| `total_mrr` | `SUM([mrr])` | MRR |
| `paid_users` | `SUM_IF([users], [tier] != "Free")` | Платящие пользователи |
