import streamlit as st
st.set_page_config(page_title="Mera Portfolio Bhaiiii")
st.sidebar.title("Details")
m=st.sidebar.radio("Go to",["Home","Amritha","Shoppiiee","Contact"])
if m=="Home":
    st.header("Kiki Botique")
    st.subheader("Handmade Kalamkari Kurtas")
    st.write("Welcome to our Botique")
    st.write("Have a great shopping ahead!")
elif m=="Amritha":
    st.header("Amritha Nandakumar")
    st.subheader("Fashion Desinger")
    st.write("""
    -Coimbatore
    -Bangalore
    """)
elif m=="Shoppiiee":
    st.header("Kalamkari Kurtas")
    st.subheader("Choose your pick!")
    
    p=250
    p2=200
    p3=350
    if "t1" not in st.session_state:
        st.session_state.t1 = 0
    if "t2" not in st.session_state:
        st.session_state.t2 = 0
    if "t3" not in st.session_state:
        st.session_state.t3 = 0
    if st.button("A:Black with ivory"):
        st.session_state.t1 += p
            
    if st.button("B:Red with blue"):
        st.session_state.t2 += p2
            
    if st.button("C:Green with yellow"):
        st.session_state.t3 += p3
            
    total = st.session_state.t1 + st.session_state.t2 + st.session_state.t3
    if st.button("Total:"):
        st.write(f"View total:{total}")
elif m=="Contact":
    st.header("Customer details:")
    email=st.text_input("Enter your email ID")
    feed=st.text_area("Enter your review:")
    if st.button("SUBMIT"):
        st.success("THANKS FOR YOUR FEEDBACK")