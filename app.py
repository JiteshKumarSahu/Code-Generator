import streamlit as st
import requests

key= st.secrets["OPENROUTER_API_KEY"]

st.title("😊Jitesh Code Generator")
prompt = st.text_area("Enter Your Problm: ")
language = st.selectbox("Select Programming Language", ["python","c","c++","java","javascript"])

if st.button("Make Code"):
    if prompt:
        with st.spinner("Generate code wait ......"):
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json"
            }

            body ={
                "model" : "openai/gpt-4o-mini",
                "messages" : [
                    {
                        "role": "user",
                        "content": f"Generate begineer-friendly code in {language}. Requirement:{prompt}"
                    }
                ]
            }

            try:
                response = requests.post(
                    url,
                    headers=headers,
                    json=body,
                    timeout=60
                )
                response.raise_for_status()
                result= response.json()
                code = result["choices"][0]["message"]["content"]
                st.success("Your Program is Ready")
                st.code(code, language=language)

            except requests.RequestException as e:
                st.error(f"API Error:{e}")


            except (KeyError, IndexError):
                st.error("Invalid API response")

    else:
        st.warning("Please Enter Problem in Prompt")