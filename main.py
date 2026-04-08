import streamlit as st
st.title("Streamlit App")
home_page= st.Page(
    page= "storm/home.py",
    title= "HOME",
    #icon= ":material\user:"
)
profile_page= st.Page(
    page= "storm/profile.py",
    title= "PROFILE",
    #icon= ":material\user:",
    default= True
)
contact_page= st.Page(
    page= "storm/contact.py",
    title= "CONTACT US",
    #icon= ":material\user:"
)

#nb= st.navigation(pages=[home_page, profile_page, contact_page])
nb = st.navigation({
    'Info' : [home_page, profile_page],
    'Useful Links' : [contact_page]
})

st.logo("download (10).jpg")
st.sidebar.text("Powered by: Bee")
nb.run()
