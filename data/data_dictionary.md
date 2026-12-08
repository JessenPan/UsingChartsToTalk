# 数据字典

## sales_monthly.csv

- `month`：月份，格式为 YYYY-MM
- `revenue`：当月收入，人民币元
- `orders`：订单数
- `avg_order_value`：平均客单价，元/订单
- `new_customers`：新客户数
- `repeat_purchase_rate`：重复购买率，比例而非百分数
- `marketing_spend`：营销投入，人民币元
- `refund_rate`：退款率，比例而非百分数

## channel_funnel.csv

- `channel`：渠道名称
- `impressions`：曝光次数
- `visits`：访问次数
- `leads`：线索数
- `orders`：订单数
- `revenue`：渠道归因收入，人民币元
- `spend`：渠道投入，人民币元

## Flow-chart practice note

The channel fields can support a teaching Sankey example when the rows share one reporting period and the stage counts use the same record definition. The supplied file does not state a reporting period or attribution exclusivity, so a Sankey demo must label those limits. The demo treats visits, leads, and orders as stage counts and shows aggregate drop-off after the channel source.

## 练习限制

这些是教学用合成数据，不代表真实业务。渠道归因口径、客户生命周期价值、毛利、库存和增量贡献都没有提供，因此不能仅凭收入或 ROAS 做完整预算决策。
