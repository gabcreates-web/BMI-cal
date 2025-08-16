import streamlit as st

st.markdown(
    """
    <h2 style="text-align: center; font-size: 53px;">BMI Calculator</h2>
    """,
    unsafe_allow_html=True
)

weight = st.number_input("Enter your weight (pounds):", min_value=0)
height = st.number_input("Enter your height (inches):", min_value=0)

if st.button("Calculate BMI"):
    if weight in [0, 1] or height in [0, 1]:
        st.write("Please put in a valid number for both weight and height.")
    else:
        bmi = weight / (height ** 2) * 703
        # Display BMI prominently
        st.markdown(f"<h1 style='text-align: center; font-size: 80px;'>Your BMI is {bmi:.2f}</h1>", unsafe_allow_html=True)

        # Determine the category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Healthy Weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obesity"

        # Show the category
        st.markdown(f"<p style='font-size: 20px; text-align: center;'>Category: <strong>{category}</strong></p>", unsafe_allow_html=True)

        # Show the thresholds
        st.markdown(
            """
            <p style="font-size: 14px; text-align: center;">
            <strong>Thresholds:</strong><br>
            Underweight: Below 18.5<br>
            Healthy Weight: 18.5 to less than 25<br>
            Overweight: 25 to less than 30<br>
            Obesity: 30 or greater
            </p>
            """,
            unsafe_allow_html=True
        )

        # Side note
        st.markdown(
            "<p style='font-size: 14px; text-align: center;'>*BMI is a screening tool based on weight and height but doesn't account for individual factors like muscle or fat distribution. Consult a healthcare professional for a complete health assessment.</p>",
            unsafe_allow_html=True
        )