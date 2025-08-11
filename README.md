# Excelso-Customer-Retention-Rate
Calculate F&amp;B retail customer retention rate using cohort analysis in Excel.

## Business Understanding
• A local premium cafe with a cozy atmosphere and high-quality coffee.  
• Closer to international standards such as Starbucks, but still carrying an Indonesian feel.  
• Building customer loyalty through a comfortable and high-quality coffee experience.

## Data Source
Dummy data using Python libraries: Pandas, Numpy, Random, and Datetime.  
Contains 10,000 orders over 1 year with more than 3,000 customers and 3 loyalty categories.

## Excel Function
MINIFS, COUNTIFS, EOMONTH, ROUND, SORT, UNIQUE, TRANSPOSE.

## Cohort Table
![Excelso Cohort](https://github.com/user-attachments/assets/93e69307-c3a3-4043-a9da-a757d4efd501)

## Retention Rate Table
![Excelso Rate](https://github.com/user-attachments/assets/72309a3c-892c-4063-9e2e-84e74e00d76a)

## 1. Business Question: Why does customer retention decline significantly after the first month?
### Insights
• The table shows that in all cohorts, retention in month 1 (column 1) dropped dramatically from 100% to an average of 20-27%, and continued to decline progressively each month.  
• For example, the January-24 cohort started with 826 customers, but only 173 (21%) returned the following month, and only 49 (6%) remained at month 12.
### Recommendations
• Loyalty program immediately after the first purchase.  
• Special promotions for repeat visits in the second or third week.  
• Personalized follow-up via WhatsApp/SMS/email.

## 2. Business Question: Are there seasonal trends that influence the behavior of new customers?
### Insights
• The highest number of new customers appeared in January (826) and continued to decline each month, to only 57 new customers in December.  
• This trend shows that the peak season is at the beginning of the year, possibly due to the year-end holidays or special promotions.
### Recommendations
• Design a major acquisition and promotion campaign ahead of the start of the year (December-January).  
• Ensure operational capacity (staff, raw materials) is ready to welcome a surge of new customers during the peak period.  
• Take advantage of this momentum to instill repeat visits through multi-visit vouchers.

## 3. Business Question: Are there specific retention initiatives that increase loyalty in certain months?
### Insights
Several cohorts showed positive anomalies:  
• The May-24 cohort had higher 5-month retention (26%) than the previous month, which could indicate a successful loyalty program or campaign.  
• The July-24 cohort also showed a spike in the 5th month (29%), indicating possible activities that encouraged repeat visits.
### Recommendations
• Conduct an audit of marketing or promotional initiatives carried out in May and July: were there any specific campaigns, collaborations, or events.  
• If proven effective, replicate the strategy in months with low retention.  
• Use A/B testing to understand which campaigns are most effective in increasing retention.
