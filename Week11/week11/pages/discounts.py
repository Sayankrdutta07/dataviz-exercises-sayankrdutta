import streamlit as st
from utils import load_data


df = load_data()
discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]

discounted_sales_share = discounted['sales'].sum() / df['sales'].sum()
discounted_margin = discounted['profit'].sum() / discounted['sales'].sum()
full_price_margin = full_price['profit'].sum() / full_price['sales'].sum()
margin_gap = (discounted_margin - full_price_margin) * 100
loss_lines = int((df['profit'] < 0).sum())

st.title('How do discounts affect profit?')
st.caption('All Superstore order lines. Discounted lines have discount greater than zero.')

c1, c2, c3 = st.columns(3)
c1.metric('Share of sales discounted', f'{discounted_sales_share:.1%}', border=True)
c2.metric('Margin on discounted lines', f'{discounted_margin:.1%}',
          f'{margin_gap:+.1f} percentage points vs full-price lines',
          delta_color='blue' if margin_gap >= 0 else 'orange', border=True)
c3.metric('Loss-making order lines', f'{loss_lines:,}', border=True)
