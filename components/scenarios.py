import streamlit as st

def compute_confidence_bounds(prediction, rolling_vol, z=1.0):
    """
    z = confidence multiplier
    1.0 ≈ 68%
    1.65 ≈ 90%
    """
    lower = prediction - z * rolling_vol
    upper = prediction + z * rolling_vol
    return lower, upper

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

