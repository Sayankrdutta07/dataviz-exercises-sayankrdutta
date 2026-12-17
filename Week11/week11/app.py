import streamlit as st

st.set_page_config(page_title='Superstore Performance', page_icon=':material/storefront:', layout='wide')

pg = st.navigation({
    'Monitor': [
        st.Page('pages/overview.py', title='How is the business performing?',
                icon=':material/monitoring:', default=True),
    ],
    'Diagnose': [
        st.Page('pages/products.py', title='Which products make and lose money?',
                icon=':material/category:'),
        st.Page('pages/discounts.py', title='How do discounts affect profit?',
                icon=':material/percent:'),
    ],
}, position='top')

pg.run()
