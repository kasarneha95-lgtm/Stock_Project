
import streamlit as st  # frontend UI design
import numpy as np
import joblib

model = joblib.load('stock_price_15m.pkl')
st.title('Stock Market Prediction')   # main title
st.write('Enter inputs to predict estimated Stock Closeing price !')  # subtitle

open_price = st.number_input('Stock Open Price',step=10.0)
high_price = st.number_input('Stock High Price',step=10.0)
low_price = st.number_input('Stock Low Price',step=10.0)
volume = st.number_input('Stock Volume',step=50.0)


if st.button('Perdict Price'):
  X = np.array([[open_price,high_price,low_price,volume]])
  pred = model.predict(X)[0]
  st.success(f'Estimated Closing Price : {pred:.2f}') 
