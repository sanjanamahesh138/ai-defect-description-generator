import streamlit as st

from backend.defect_service import DefectService
from backend.prompt_builder import build_prompt
from backend.llm_service import generate_description

st.set_page_config(
    page_title="AI Defect Description Generator",
    page_icon="🔍",
    layout="wide"
)

service = DefectService()

st.title("🔍 AI Defect Description Generator")

st.write(
    "Generate clean and standardized defect descriptions using GenAI."
)

codes = service.get_defect_codes()

selected_code = st.selectbox(
    "Select Defect Code",
    codes
)

observation = st.text_area(
    "What defect do you see?",
    height=150,
    placeholder="Example: Deep scratch observed near mounting bracket and paint damage around edge."
)

if st.button("Generate Description"):

    if observation.strip() == "":
        st.warning(
            "Please enter defect observation."
        )

    else:

        defect_data = service.get_defect_details(
            selected_code
        )

        prompt = build_prompt(
            defect_data,
            observation
        )

        with st.spinner(
            "Generating defect description..."
        ):

            result = generate_description(
                prompt
            )

        st.success(
            "Description Generated"
        )

        st.subheader(
            "Clean Defect Description"
        )

        st.text_area(
            "",
            value=result,
            height=180
        )

        st.subheader(
            "Defect Context"
        )

        st.json(defect_data)