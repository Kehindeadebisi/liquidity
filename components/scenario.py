import streamlit as st

def scenario_selector(prediction, lower, upper):
    st.subheader("Liquidity Planning Scenarios")

    scenario = st.radio(
        "Select scenario",
        ["Conservative", "Expected", "Optimistic"]
    )

    if scenario == "Conservative":
        st.metric(
            "Planned Liquidity (KES)",
            f"{lower:,.0f}",
            help="Downside planning buffer"
        )
    elif scenario == "Expected":
        st.metric(
            "Planned Liquidity (KES)",
            f"{prediction:,.0f}",
            help="Model point estimate"
        )
    else:
        st.metric(
            "Planned Liquidity (KES)",
            f"{upper:,.0f}",
            help="Upside availability"
        )
