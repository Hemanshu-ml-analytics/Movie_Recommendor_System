import joblib
import pickle
import pandas as pd
import streamlit as st

# with open(r"C:\Users\Dell\Downloads\movies (2).pkl", "rb") as f:
#     print(f.read(10))
movies = joblib.load(r"C:\Users\Dell\Downloads\movies.pkl")
print(type(movies))
print(movies.head())

similarity = joblib.load(r"C:\Users\Dell\Downloads\similarity.pkl")
print(similarity)

# print(movies['title'])
st.title('Movie Recommendation')
selected_movie=st.selectbox('movies',movies['title'].values)

#  movie recommended function

def recommend(movie):
  indexed=movies[movies['title']==movie].index[0]

    # the array is assign to similar variable  similar=similarity[indexed]

  distances=sorted(list(enumerate(similarity[indexed])),reverse=True,key=lambda x:x[1])
  recommended_movie = []
  for i in distances[1:6]:
    recommended_movie.append(movies.iloc[i[0]].title)
  return recommended_movie
if st.button('Recommend_movie'):
    recommend=recommend(selected_movie)
    for i in recommend:
        st.write(i)