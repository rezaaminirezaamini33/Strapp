import streamlit as st
import pandas as pd

con1 = st.container()
con1.header("شلم باز")
state = st.session_state
if "target" not in state:
    state.target = None
if "team1" not in state:
    state.team1 = 0
if "team2" not in state:
    state.team2 = 0
if "reach" not in state:
    state.reach = 0
if "hakem_new_score" not in state:
    state.hakem_new_score = 0
if "other_new_score" not in state:
    state.other_new_score = 0
if "t1scorelist" not in state:
    state.t1scorelist = []
if "t2scorelist" not in state:
    state.t2scorelist = []
if "panel" not in state:
    state.panel = None
con1.subheader("حاکم")
hakem = con1.selectbox(label=" ",options=["تیم اول","تیم دوم"])
target = con1.select_slider(label="هدف",options=[100,105,110,115,120,125,130,135,140,145,150,155,
160,165,170,175,180,185,190,195,200])
con2 = st.container()
start = con2.button(label="شروع")
if start:
    state.target = target
con2.subheader(state.target)
reac = con2.select_slider(label="امتیاز حریف",options=[0,5,10,15,20,25,30,
35,40,45,50,55,60,65,70,75,80,85,90,95,100,105,110,115,120,125,130,135,140,145,150,155,
160,165,170,175,180,185,190,195,200])
if con2.button(label="ثبت"):
    state.reach = reac
    if state.reach > 100:
        state.hakem_new_score = (-330)
        state.other_new_score = state.reach - 100
    elif state.reach > 200 - state.target :
        state.hakem_new_score = ((-1)*state.target)
        state.other_new_score = state.reach
        print(state.reach)
        print(state.hakem_new_score)
        print(state.other_new_score)
    else:
        state.hakem_new_score = 200 - state.reach
        state.other_new_score = state.reach
    if hakem == "تیم اول":
        state.team1 += state.hakem_new_score
        state.team2 += state.other_new_score
        state.t1scorelist.append(state.hakem_new_score)
        state.t2scorelist.append(state.other_new_score)
    if hakem == "تیم دوم":
        state.team2 += state.hakem_new_score
        state.team1 += state.other_new_score
        state.t1scorelist.append(state.other_new_score)
        state.t2scorelist.append(state.hakem_new_score)
df = pd.DataFrame({"تیم اول":state.t1scorelist,"تیم دوم":state.t2scorelist})
state.panel = con2.dataframe(df,hide_index=True)

con2.write(f"تیم اول {state.team1}")
con2.write(f"تیم دوم {state.team2}")
