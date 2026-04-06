import numpy as np
import streamlit as st

st.set_page_config(page_title="Random Integer Generation")

if "results" not in st.session_state:
    st.session_state.results = []

chosen_state = ""


def randomiser(lower, upper, run_number):
    results = []
    num_results = []
    num_results = np.random.choice(
        np.arange(lower, upper),
        size=run_number,
        replace=False
    )
    
    for result in num_results:
        if result % 17 == 0:
            message = f"Your random result: {result} - Chriti wins!!"
        else:
            message = f"Your random result: {result}"
        results.append(message)
    return results


def EM_numbers():
    run_number = 5
    lower_lim = 1
    upper_lim = 51
    return lower_lim, upper_lim, run_number


def EM_stars():
    run_number = 2
    lower_lim = 1
    upper_lim = 13
    return lower_lim, upper_lim, run_number


st.header("Random Integer Generation")

st.write("Select the RNG of your choice. The sliders only need to be set for the true RNG, the parameters for the Euromillionen (EM) are preset.")

with st.form("Enter your boundary conditions:"):
    run_number = st.slider("Number of runs:", min_value=1, max_value=100)
    lower_lim = st.slider("Choose a lower limit:", min_value=1, max_value=100)
    upper_lim = st.slider("Choose an upper limit:", min_value=1, max_value=100)
# if upper_lim < lower_lim:
#     st.error("Upper limit must be higher than the lower limit!")
    submit_truRNG = st.form_submit_button("Run RNG")
    submit_EM_numbers = st.form_submit_button("EM numbers")
    submit_EM_stars = st.form_submit_button("EM stars")

output = st.container()

if submit_truRNG:
    chosen_state = "True RNG Results:"
    if upper_lim <= lower_lim:
        st.error("Higher limit must be greater than Lower limit!")
    else:
        st.session_state.results = randomiser(lower_lim, upper_lim, run_number)

if submit_EM_numbers:
    chosen_state = "Your Euromillion Tips:"
    lower_lim, upper_lim, run_number = EM_numbers()
    st.session_state.results = randomiser(lower_lim, upper_lim, run_number)

if submit_EM_stars:
    chosen_state = "Your Euromillion Stars:"
    lower_lim, upper_lim, run_number = EM_stars()
    st.session_state.results = randomiser(lower_lim, upper_lim, run_number)

with output:
    st.write(chosen_state)
    for i, val in enumerate(st.session_state.results, 1):
        st.write(f"{i}: {val}")



