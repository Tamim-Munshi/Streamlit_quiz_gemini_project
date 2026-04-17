import streamlit as st

from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

st.title ("Note summary and quiz maker")
st.markdown("Upload upto 3 images to generate note summary and quizees")
st.divider()

with st.sidebar:
    st.header("controls")
    
    # image niye kaj korsi

    images = st.file_uploader("upload the phptos of your note ",
                     type = ['jpg','jepg','png'],
                     accept_multiple_files=True
                     )
    
    pil_images=[]

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images :
        if len(images)>3:
            st.error("Upload at max 3 images ")
        else:
            st.subheader("Uploaded images ")
            col = st.columns(len(images))
            
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

# difficulaty

    selected_option = st.selectbox("Enter the difficulaty for quiz",
             ("EASY","MEDIUM","HARD"),
             index= None )
    
    if selected_option:
        st.markdown(f"you selected (**{selected_option}**) as difficality of your quiz")
    


    pressed= st.button("click the button to initiate AI",type = "primary")


if pressed:
    if not images:
        st.error("you must one image")
    if not selected_option:
        st.error("you must select a difficulty")

    if images and selected_option:
        # note 
        with st.container(border=True):
            st.subheader("your note")
            #this portion below wil be replaced by Api call

            with st.spinner("AI is writing for you "):
                generated_notes=note_generator(pil_images)
            
                st.markdown(generated_notes)


        #audio 

        with st.container(border=True):
            st.subheader("your audio ",anchor=False)
            #this portion below wil be replaced by Api call
            with st.spinner("AI is writing for you "): 
                #clearing markdown 
                generated_notes=generated_notes.replace("#","")
                generated_notes=generated_notes.replace("*","")
                generated_notes=generated_notes.replace("-","")
                generated_notes=generated_notes.replace(",","")
                generated_notes=generated_notes.replace("'","")
                generated_notes=generated_notes.replace("","")



                audio_transcript= audio_transcription(generated_notes)
                st.audio(audio_transcript)

        #quiz
        with st.container(border=True):
            st.subheader(f"your ({selected_option}) quiz will be shown here ",anchor=False)
            #this portion below wil be replaced by Api call
            with st.spinner("AI is writing for you "):
                quizzes= quiz_generator(pil_images,selected_option)


                st.markdown(quizzes)
