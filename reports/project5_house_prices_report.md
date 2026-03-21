# 📊 Project 5: House Prices Finance Analysis Report

## 📋 Executive Summary
Real estate pricing analysis (300 properties). Factors: area, bedrooms/bathrooms, age, location (City/Rural/Suburb), type (House/Villa/Apartment).  
**Key Finding**: Location & Area explain 60%+ price variance; City Center premium **+65%** vs Rural.

## 🎯 Key Insights

### 1. Price Drivers (Correlation)
| Feature | Corr w/ Price | Impact |
|---------|---------------|--------|
| Area    | 0.62         | Strong |
| Bedrooms| 0.28         | Medium |
| Bathrooms| 0.25       | Medium |
| Age     | -0.12        | Weak  |

### 2. Location Premiums (Avg Price)
| Location    | Avg Price | vs Rural |
|-------------|-----------|----------|
| City Center | 35.2M    | +76%    |
| Suburb      | 25.1M    | +25%    |
| Rural       | 20.1M    | -       |

### 3. Property Type Performance
- **Villas**: 32.4M avg (best ROI)
- **Houses**: 24.8M
- **Apartments**: 21.5M

![Price vs Area](visualizations/project5_price_area_scatter.png)
![Location Prices](visualizations/project5_location_boxplot.png)

## 💡 Investment Recommendations
1. **Buy City Center Villas**: Highest appreciation potential
2. **Larger Area Priority**: Each 1000sqft ~+8M price
3. **Newer Properties**: Avoid >30yr (3-5% discount)
4. **Suburb Growth**: Emerging value post-Rural

## 🛠️ Technical Details
- **Tools**: Pandas, Seaborn, Matplotlib
- **Notebook**: [project5_house_prices_finance_analysis.ipynb](notebooks/project5_house_prices_finance_analysis.ipynb)

**Status**: ✅ Analysis Complete | Week 4 Specialized Analyses**

