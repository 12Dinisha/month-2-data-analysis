import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)

def load_and_prepare_data(csv_path, date_col='date', index_date=True):
    """Load CSV and prepare datetime index."""
    df = pd.read_csv(csv_path)
    df[date_col] = pd.to_datetime(df[date_col])
    if index_date:
        df.set_index(date_col, inplace=True)
    return df

def city_weather_stats(df, group_cols=['city'], value_cols=['temp_avg', 'humidity', 'precip', 'wind_speed']):
    \"\"\"Group stats by city(ies).\"\"\"
    return df.groupby(group_cols)[value_cols].agg(['mean', 'std'])

def plot_temp_timeseries(df, time_col='date', y_col='temp_avg', hue_col='city', save_path=None):
    """Temperature time series lineplot."""
    plt.figure(figsize=(14, 8))
    sns.lineplot(data=df.reset_index(), x=time_col, y=y_col, hue=hue_col)
    plt.title(f'{y_col.replace("_", " ").title()} Trends Over Time by {hue_col.title()}', fontweight='bold')
    plt.ylabel(y_col.replace('_', ' ').title())
    plt.xlabel(time_col.title())
    plt.legend(title=hue_col.title())
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def plot_seasonal_box(df, x_col='season', y_col='temp_avg', hue_col='city', save_path=None):
    \"\"\"Seasonal boxplot.\"\"\"
    plt.figure(figsize=(12, 6))
    sns.boxplot(data=df, x=x_col, y=y_col, hue=hue_col)
    plt.title(f'{y_col.replace("_", " ").title()} Distribution by {x_col.title()} and {hue_col.title()}')
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def plot_city_comparison(df, group_col='city', value_col='temp_avg', save_path=None):
    \"\"\"City avg comparison bar.\"\"\"
    city_avg = df.groupby(group_col)[value_col].mean()
    city_avg.plot(kind='bar', color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
    plt.title(f'Average {value_col.replace("_", " ").title()} by {group_col.title()}')
    plt.ylabel(value_col.replace('_', ' ').title())
    plt.xlabel(group_col.title())
    plt.xticks(rotation=0)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def plot_correlation_heatmap(df, cols=None, save_path=None):
    \"\"\"Correlation heatmap.\"\"\"
    if cols is None:
        cols = ['temp_avg', 'humidity', 'precip', 'wind_speed']
    corr = df[cols].corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, fmt='.2f')
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    return corr

def hottest_city(df, group_col='city', value_col='temp_avg'):
    \"\"\"Identify hottest city.\"\"\"
    return df.groupby(group_col)[value_col].mean().idxmax()

