import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post
from engagement_predictor import predict_engagement
from llm_helper import get_llm

# Options for length and language
length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish", "Telugu"]

# Main app layout
def main():
    st.subheader("LinkedIn Post Generator with Engagement Optimizer")
    api=st.sidebar.text_input("Enter api_key",type="password")
    if not api:
        st.warning("please enter your api key in the sidebar to continue")
        return
    llm=get_llm(api)
    col1, col2, col3,col4 = st.columns(4)

    fs = FewShotPosts()
    tags = fs.get_tags()

    with col1:
        selected_tag = st.selectbox("Topic", options=tags)

    with col2:
        selected_length = st.selectbox("Length", options=length_options)

    with col3:
        selected_language = st.selectbox("Language", options=language_options)
    with col4:
        custom_text=st.text_input("write your own")

    # Generate Button
    if st.button("Generate"):
        post=generate_post(selected_length,selected_language,selected_tag,custom_text,llm)
        
        st.markdown("### Generated Post")
        st.write(post)

        # Predict engagement
        engagement_result = predict_engagement(post)
        st.markdown("### Engagement Prediction")
        st.write(engagement_result)

# Run the app
if __name__ == "__main__":
    main()
