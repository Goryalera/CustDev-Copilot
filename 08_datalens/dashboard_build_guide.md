# DataLens: сборка 4 дашбордов

## Подготовленные данные

| CSV | Назначение |
|---|---|
| `synthesis_runs.csv` | Сравнение ручного и AI-синтеза |
| `pains.csv` | Карта болей и приоритетов |
| `funnel.csv` | Переход от research к roadmap |
| `unit_economics.csv` | Стоимость обработки и маржинальность |
| `revenue_model.csv` | Прогноз пользователей и MRR |

## Шаг 1. Подключить данные

1. Создать подключение типа `Файл` или загрузить CSV в Object Storage / Google Sheets.
2. Для каждого CSV создать отдельный dataset.
3. Проверить кодировку UTF-8 и разделитель `,`.
4. Добавить вычисляемые поля из `calculated_fields.md`.

## Дашборд 1. Эффективность синтеза

| Чарт | Тип | Поля |
|---|---|---|
| Время на интервью | Столбчатый | X = `method`, Y = `AVG(time_min)` |
| Найдено тем | Столбчатый | X = `method`, Y = `AVG(themes_found)` |
| Time saved | Индикатор | `time_saved_pct` |
| Recall | Индикатор | `recall_ai_avg` |
| Hallucination | Индикатор | `hallucination_rate` |

Фильтры: `segment`, `source`.

## Дашборд 2. Карта болей

| Чарт | Тип | Поля |
|---|---|---|
| Top pains | Treemap / bar | `theme_name`, `frequency`, `severity` |
| Priority matrix | Scatter | X = `frequency`, Y = `severity`, color = `is_hypothesis_seed` |
| Research -> roadmap | Funnel / bar | `step_name`, `count`, sort by `step_order` |

## Дашборд 3. Unit-экономика

| Чарт | Тип | Поля |
|---|---|---|
| Cost per interview | Bar | `model_class`, `cost_per_interview_rub` |
| Margin by tier | Bar / waterfall | `tier`, `gross_margin_pct` |
| Sensitivity | Table | модель, тариф, COGS, маржа |

## Дашборд 4. Бизнес-модель

| Чарт | Тип | Поля |
|---|---|---|
| MRR forecast | Line / area | X = `month`, Y = `SUM(mrr)`, color = `tier` |
| Users by tier | Stacked area | X = `month`, Y = `SUM(users)`, color = `tier` |
| LTV/CAC | Indicator | 6,6 |
| Payback | Indicator | 3 месяца |

## Визуальный стиль

- один акцентный цвет для AI/Pro;
- нейтральный цвет для manual/Free;
- проценты в формате `0,0%`;
- деньги в рублях с разделителем тысяч;
- на каждом дашборде короткий текстовый вывод сверху.
