import streamlit as st

from generator import generate_password

st.set_page_config(page_title="Secure Password Generator", page_icon="🔒")

# Streamlit has no built-in "copy" button, so this small component runs the
# browser's clipboard code when clicked.
copy_button = st.components.v2.component(
    "copy_button",
    html='<button type="button">Copy to clipboard</button>',
    css="""
    button {
        width: 100%;
        min-height: 2.5rem;
        font: inherit;
        color: var(--st-text-color);
        background: var(--st-background-color);
        border: 1px solid var(--st-border-color);
        border-radius: var(--st-button-radius);
        cursor: pointer;
    }
    button:hover, button:focus-visible {
        color: var(--st-primary-color);
        border-color: var(--st-primary-color);
    }
    """,
    js="""
    export default function ({ data, parentElement }) {
        const button = parentElement.querySelector("button");
        button.textContent = "Copy to clipboard";
        button.onclick = async () => {
            try {
                await navigator.clipboard.writeText(data);
                button.textContent = "Copied!";
            } catch {
                button.textContent = "Copy failed - select the password instead";
            }
        };
    }
    """,
)


def new_password():
    st.session_state.password = generate_password()


if "password" not in st.session_state:
    new_password()

st.title("Secure Password Generator")
st.write("12-16 random characters with upper case, lower case, numbers and symbols.")

st.code(st.session_state.password, language=None)

generate_column, copy_column = st.columns(2)
with generate_column:
    st.button(
        "Generate new password", type="primary", on_click=new_password, width="stretch"
    )
with copy_column:
    copy_button(data=st.session_state.password, key="copy")
