import streamlit as st

st.set_page_config(page_title='Tanvir Hussain | Portfolio', page_icon='💼', layout='wide')

st.markdown('''<style>
.stApp{background:linear-gradient(145deg,#091322,#10283b);color:#eaf2ff}h1,h2,h3{color:#eaf2ff!important}p,li{line-height:1.7}.block-container{max-width:1120px;padding-top:3rem}.hero{padding:35px 0 50px}.eyebrow{color:#54dfc2;letter-spacing:3px;font-weight:700}.hero-title{font-size:clamp(2.5rem,6vw,5rem);font-weight:800;line-height:1.1}.highlight{color:#54dfc2}.muted{color:#b6c9db}.box{background:#14283c;border:1px solid #345168;border-radius:16px;padding:22px;margin:10px 0}.small{color:#54dfc2;font-weight:600}.stButton button{border-radius:25px}.stTabs [data-baseweb="tab"]{color:#d5e6f5}
</style>''',unsafe_allow_html=True)

with st.sidebar:
    st.title('TH · Portfolio')
    st.caption('London, United Kingdom')
    st.markdown('**Tanvir Hussain**')
    st.write('Assessment Officer | MSc Computer Science & Technology')
    st.link_button('LinkedIn ↗','https://www.linkedin.com/in/tanvir-hussain9797/',use_container_width=True)
    st.link_button('Email me','mailto:Hussain.tanvir.lu@gmail.com',use_container_width=True)
    st.markdown('📞 +44 7947 660362')
    st.divider()
    st.caption('TH')

st.markdown('''<div class="hero"><div class="eyebrow">WELCOME TO MY PORTFOLIO</div><div class="hero-title">Hi, I’m <span class="highlight">Tanvir Hussain.</span></div><h3>Higher Education Assessment & Administration Professional</h3><p class="muted">MSc Computer Science and Technology (Distinction) · Academic operations · Data and digital skills</p></div>''',unsafe_allow_html=True)

about, experience, education, skills, certifications, contact = st.tabs(['About','Experience','Education','Skills Explorer','Certifications','Contact'])
with about:
    st.header('Professional Profile')
    st.write('Higher Education Assessment and Administration Professional with an MSc in Computer Science and Technology (Distinction) from Ulster University and experience across UK and international education settings. Currently working as an Assessment Officer, with experience in assessment and examination administration, student records management, results processing, academic regulations and quality assurance. I work with academic departments and university stakeholders, including those involved in the Canterbury Christ Church University (CCCU) partnership.')
    cols=st.columns(3)
    for col,(title,desc) in zip(cols,[('Assessment operations','Coordination, submissions, moderation and reporting'),('Student-focused support','Guidance, communication and records'),('Technology & data','Excel, SQL, Python and learning platforms')]):
        with col: st.markdown(f'<div class="box"><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
with experience:
    st.header('Professional Experience')
    roles=[('Assessment Officer','Elizabeth School of London, UK','August 2026 – Present',['Coordinate assessment and examination administration, ensuring compliance with regulations and deadlines.','Support assessment processes linked to the CCCU partnership.','Liaise with academic departments and stakeholders on preparation, moderation and reporting.','Maintain accurate assessment records, process results and respond to enquiries.','Monitor schedules and contribute to quality assurance documentation.']),('Examination Invigilator','Mossbourne Federation, London','April 2025 – July 2025',['Supported examinations in accordance with JCQ regulations.','Verified candidate attendance, maintained records and reported incidents.','Maintained professionalism, confidentiality and examination integrity.']),('Head of Institute','AC Tech Institute, Bangladesh','January 2024 – January 2025',['Led academic programmes and daily institutional operations.','Worked with faculty on curriculum and teaching coordination.','Delivered learning sessions and implemented institutional improvements.']),('IT Instructor','AC Tech Institute, Bangladesh','March 2023 – December 2023',['Delivered IT lectures, practical sessions and interactive learning activities.','Adapted teaching to varied learning needs.','Collaborated on teaching materials and curriculum development.'])]
    for role,org,dates,items in roles:
        with st.expander(f'{role} | {org} | {dates}',expanded=(role=='Assessment Officer')):
            for item in items: st.markdown('- '+item)
with education:
    st.header('Education')
    st.markdown('**MSc Computer Science and Technology**  \nUlster University, London · February 2026  \n**Distinction (70%)**')
    st.divider()
    st.markdown('**BSc Computer Science and Engineering**  \nLeading University, Sylhet · May 2022  \n**GPA 3.38/4.00** · WES-equivalent GPA 3.41/4.00')
with skills:
    st.header('Interactive Skills Explorer')
    categories={'Assessment & Administration':['Assessment coordination','Examination procedures','Results processing','Quality assurance','Student records','Stakeholder communication','Academic regulations'], 'Education Platforms':['Blackboard','Moodle','Microsoft Office','Digital documentation'], 'Data & Analytics':['Excel','SQL','Python','Pandas','Data analysis'], 'Software Development':['C','Java','Python','JavaScript','ASP.NET Core','React.js','Cloud technologies']}
    selection=st.selectbox('Choose a skill category',list(categories))
    st.markdown(' '.join(f'`{item}`' for item in categories[selection]))
    search=st.text_input('Search across all skills',placeholder='e.g. Python or Blackboard')
    if search:
        found=[(category,skill) for category,items in categories.items() for skill in items if search.casefold() in skill.casefold()]
        if found:
            for category,skill in found: st.write(f'✅ **{skill}** · {category}')
        else: st.info('No matching skill found. Try a different keyword.')
with certifications:
    st.header('Certifications & Leadership')
    for item in ['AI Mastery Bootcamp: Complete Guide · Udemy (2026)','Data Analytics Masterclass: Basics to Advanced · Udemy (2026)','First Aid Training · ASDA UK','General Secretary · Leading University Computer Club (2021–2022)']:
        st.markdown('- '+item)
with contact:
    st.header('Let’s Connect')
    st.write('Interested in higher education administration, assessment operations, or technology? Get in touch.')
    st.link_button('📧 Email Tanvir','mailto:Hussain.tanvir.lu@gmail.com')
    st.link_button('🔗 LinkedIn','https://www.linkedin.com/in/tanvir-hussain9797/')
    st.write('📞 +44 7947 660362  |  📍 London, UK')

st.divider()
st.caption('© Tanvir Hussain')
