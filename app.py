import streamlit as st
import pandas as pd
import numpy as np


st.set_page_config(page_title="Home Loan EMI Calculator", layout="centered")


def calculate_emi(principal: float, annual_rate: float, years: int) -> float:
    """Calculate monthly EMI for a loan."""
    monthly_rate = annual_rate / 12 / 100  # convert annual % to monthly fraction
    n_months = years * 12

    if monthly_rate == 0:
        return principal / n_months

    emi = principal * monthly_rate * (1 + monthly_rate) ** n_months / (
        (1 + monthly_rate) ** n_months - 1
    )
    return emi


def main():
    st.title("🏠 Home Loan EMI Calculator")
    st.write(
        "Use the sliders below to estimate your monthly EMI for a home loan. "
        "The pie chart shows how much you pay towards **principal** vs **interest** "
        "over the full tenure."
    )

    # Inputs
    st.subheader("Loan Details")

    col1, col2 = st.columns(2)

    with col1:
        loan_amount_lakhs = st.slider(
            "Loan Amount (in Lakhs)",
            min_value=10,
            max_value=100,
            value=50,
            step=1,
            help="10 Lakhs = 1,000,000; 100 Lakhs = 10,000,000",
        )

        principal = loan_amount_lakhs * 100_000  # convert lakhs to amount

    with col2:
        interest_rate = st.slider(
            "Interest Rate (% p.a.)", min_value=6.0, max_value=12.0, value=8.0, step=0.1
        )

    tenure_years = st.slider("Tenure (Years)", min_value=1, max_value=30, value=20, step=1)

    # Calculations
    emi = calculate_emi(principal, interest_rate, tenure_years)
    n_months = tenure_years * 12
    total_payment = emi * n_months
    total_interest = total_payment - principal

    # Output
    st.subheader("Results")

    col_emi, col_totals = st.columns(2)
    with col_emi:
        st.metric("Estimated Monthly EMI", f"₹ {emi:,.0f}")

    with col_totals:
        st.write(f"**Total Payment:** ₹ {total_payment:,.0f}")
        st.write(f"**Total Interest:** ₹ {total_interest:,.0f}")
        st.write(f"**Principal Amount:** ₹ {principal:,.0f}")

    # Pie chart: Principal vs Interest
    st.subheader("Principal vs Total Interest")

    data = pd.DataFrame(
        {
            "Component": ["Principal", "Total Interest"],
            "Amount": [principal, total_interest],
        }
    )

    pie_df = data.set_index("Component")

    st.pyplot(
        pie_df.plot.pie(
            y="Amount",
            autopct="%1.1f%%",
            figsize=(4, 4),
            legend=False,
            ylabel="",
        ).get_figure()
    )


if __name__ == "__main__":
    main()

