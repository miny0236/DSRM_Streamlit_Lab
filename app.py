
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# 1. Page configuration

st.set_page_config(page_title="First Dashboard")

st.title("My first dashboard!")
st.write("Hello World")

# 2. Text input, button and columns

col1, col2 = st.columns([0.8, 0.2])

with col1:
    name = st.text_input(
        "What is your name?",
        placeholder="What is your name?",
        label_visibility="collapsed"
    )

with col2:
    submit = st.button("Submit")

if submit and name.strip():
    st.write(f"Hello: {name.strip()}")

# 3. Bootstrapping

st.divider()
st.header("Bootstrapping")

st.markdown(
    "Estimate the uncertainty of the sample mean "
    "using bootstrap resampling."
)

sample_size = st.number_input(
    "Enter the original sample size",
    value=50,
    step=1
)

if sample_size is None or sample_size < 10:
    st.warning("Please choose a larger sample size.")
    st.stop()

if sample_size > 10000:
    st.warning("Please choose a smaller sample size.")
    st.stop()

n_bootstrap = st.slider(
    "Number of bootstrap samples",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

# Generate the original sample

rng = np.random.default_rng(42)

sample = rng.exponential(
    scale=2,
    size=int(sample_size)
)

# Generate bootstrap samples

bootstrap_means = np.array([
    rng.choice(
        sample,
        size=len(sample),
        replace=True
    ).mean()
    for _ in range(n_bootstrap)
])

# Calculate statistics

original_mean = sample.mean()
bootstrap_mean = bootstrap_means.mean()
standard_error = bootstrap_means.std(ddof=1)

lower, upper = np.percentile(
    bootstrap_means,
    [2.5, 97.5]
)

st.write(f"Original sample mean: {original_mean:.3f}")
st.write(f"Bootstrap mean: {bootstrap_mean:.3f}")
st.write(f"Standard error: {standard_error:.3f}")
st.write(f"95% confidence interval: ({lower:.3f}, {upper:.3f})")

# 4. Data visualisation

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].hist(sample, bins=20, edgecolor="black")
axes[0].set_title("Original Sample")
axes[0].set_xlabel("Values")
axes[0].set_ylabel("Frequency")

axes[1].hist(bootstrap_means, bins=20, edgecolor="black")
axes[1].set_title("Bootstrap Distribution")
axes[1].set_xlabel("Sample Mean")
axes[1].set_ylabel("Frequency")

fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 5. Selectbox and multiselect

st.divider()
st.header("About You")

course = st.selectbox(
    "What course are you studying?",
    [
        "Mathematics",
        "Data Science",
        "Computer Science"
    ],
    index=None
)

models = st.multiselect(
    "Choose your favourite models",
    [
        "NHST",
        "Linear Regression",
        "Nonlinear Regression",
        "Logistic Regression",
        "Decision Tree Regression",
        "Decision Tree Classification",
        "Clustering"
    ]
)

if course:
    st.write("Your course:", course)

if models:
    st.write("Your favourite models:", ", ".join(models))
