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
    
    def Dress():
        if st.button("A)Black with ivory "):
            p=350
            n=1
            if st.button("Add"):
                global t1
                st.session_state.n +=1
                t1=n*p
                st.success("Black with ivory selected.Thanks for your purchase. Visit us soon!")
                return t1
        if st.button("B)Red with blue"):
            p=200
            n=1
            if st.button("Add"):
                global t2
                st.session_state.n +=1
                t2=n*p
                st.success("Red with blue selected.Thanks for your purchase. Visit us soon!")
                return t2
        if st.button("C)Green with yellow "):
            p=300
            n=1
            if st.button("Add"):
                global t3
                st.session_state.n +=1
                t3=n*p
                st.success("Green with yellow selected.Thanks for your purchase. Visit us soon!")
                return t3
    
        if st.button ("VIEW TOTAL PRICE:"):
            sum=t1+t2+t3
            st.success(f"TOTAl:{sum}")
    Dress_s=Dress()
    st.write(Dress_s)
    if st.button ("VIEW TOTAL PRICE:"):
            sum=t1+t2+t3
            st.success(f"TOTAl:{sum}")
            pass


elif m=="Contact":
    st.header("Customer details:")
    email=st.text_input("Enter your email ID")
    feed=st.text_area("Enter your review:")
    if st.button("SUBMIT"):
        st.success("THANKS FOR YOUR FEEDBACK")