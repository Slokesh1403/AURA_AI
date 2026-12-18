
import sys
from pathlib import Path
import pandas as pd
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from src.ui.theme import (
    apply_theme,
    render_brand,
    render_page_header,
    render_section_title
)
from src.rag.document_manager import (
    get_all_documents,
    delete_document
)

from src.chat.chat_service import chat_with_aura
from src.ui.dashboard_home import render_dashboard_home

from src.document_processing.ingestion_service import (
    ingest_uploaded_file
)
from src.utils.logger import log_exception
from src.rag.document_store import store_document_chunks
from src.rag.rag_service import answer_with_rag
from src.rag.document_details import get_document_chunks
from src.document_processing.file_qa_service import (
    answer_from_uploaded_file
)
from src.database.connection import initialize_database
from src.database.conversation_service import (
    create_conversation,
    save_message,
    get_conversation_messages,
    get_all_conversations,
    update_conversation_title,
    delete_conversation,
    search_conversations,
    search_conversation_messages
)


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Aura AI",
    page_icon="✨",
    layout="wide"
)
apply_theme()
# Initialize PostgreSQL database tables
initialize_database()


render_page_header(
    "Aura AI",
    "Your Intelligent Multi-Industry AI Assistant",
    "✨"
)



# =====================================
# SIDEBAR NAVIGATION
# =====================================

# Initialize navigation state before widgets
if "active_page" not in st.session_state:
    st.session_state["active_page"] = "Dashboard"

if "sidebar_page" not in st.session_state:
    st.session_state["sidebar_page"] = st.session_state["active_page"]


# Sidebar navigation callback
def sync_sidebar_navigation():
    st.session_state["active_page"] = (
        st.session_state["sidebar_page"]
    )


with st.sidebar:

    render_brand()

    st.radio(
        "Navigation",
        [
            "Dashboard",
            "AI Chat",
            "Knowledge Upload",
            "Document Library",
            "Document Q&A",
            "Industry Analysis",
            "History"
        ],
        key="sidebar_page",
        on_change=sync_sidebar_navigation
    )

    st.divider()
    st.caption("Aura AI | Python Edition")


# Application page routing
page = st.session_state["active_page"]

# =====================================
# AI CHAT
# =====================================

if page == "Dashboard":

    try:
        dashboard_documents = get_all_documents()
    except Exception:
        log_exception("Dashboard document statistics failed")
        dashboard_documents = []

    try:
        dashboard_conversations = get_all_conversations()
    except Exception:
        log_exception("Dashboard conversation statistics failed")
        dashboard_conversations = []

    render_dashboard_home(
        documents=dashboard_documents,
        conversations=dashboard_conversations
    )



# =====================================
# PREMIUM AI CHAT
# =====================================

elif page == "AI Chat":

    # ---------------------------------
    # SESSION STATE
    # ---------------------------------

    if "active_conversation_id" not in st.session_state:
        st.session_state.active_conversation_id = None

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # ---------------------------------
    # CHAT HEADER
    # ---------------------------------

    st.html("""
    <div style="
        background: linear-gradient(120deg, #171b35, #172c49);
        border: 1px solid #39466b;
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 20px;
    ">
        <div style="
            color: #c4b5fd;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1.5px;
        ">
            AURA AI CONVERSATION CENTER
        </div>

        <div style="
            color: #ffffff;
            font-size: 27px;
            font-weight: 800;
            margin-top: 8px;
        ">
            Chat with Aura AI ✨
        </div>

        <div style="
            color: #cbd5e1;
            font-size: 13px;
            margin-top: 7px;
        ">
            Ask questions, explore your knowledge base
            and generate intelligent insights.
        </div>
    </div>
    """)

    # ---------------------------------
    # NEW CONVERSATION
    # ---------------------------------

    top_col1, top_col2 = st.columns([5, 1])

    with top_col1:
        st.caption(
            f"Conversation ID: "
            f"{st.session_state.active_conversation_id or 'Not started'}"
        )

    with top_col2:

        if st.button(
            "＋ New Chat",
            use_container_width=True
        ):

            new_id = create_conversation("New Conversation")

            st.session_state.active_conversation_id = new_id
            st.session_state.messages = []

            st.rerun()

    # ---------------------------------
    # CREATE INITIAL CONVERSATION
    # ---------------------------------

    if st.session_state.active_conversation_id is None:

        new_id = create_conversation("New Conversation")

        st.session_state.active_conversation_id = new_id
        st.session_state.messages = []

    # ---------------------------------
    # CHAT CONFIGURATION
    # ---------------------------------

    with st.container(border=True):

        st.markdown("#### ⚙️ Chat Configuration")

        config_col1, config_col2 = st.columns(2)

        with config_col1:

            response_mode = st.selectbox(
                "Response Mode",
                [
                    "General AI Chat",
                    "Knowledge Base (RAG)"
                ],
                key="response_mode"
            )

        with config_col2:

            industry = st.selectbox(
                "Industry Context",
                [
                    "All Industries",
                    "General",
                    "Manufacturing",
                    "Healthcare",
                    "Finance",
                    "Education",
                    "Automotive",
                    "Information Technology",
                    "Retail",
                    "General Business"
                ],
                key="chat_industry"
            )

        industry_filter = (
            None if industry == "All Industries"
            else industry
        )

        if response_mode == "Knowledge Base (RAG)":

            st.caption(
                "📚 Aura AI will retrieve relevant information "
                "from your indexed documents."
            )

        else:

            st.caption(
                "✨ Aura AI will answer using its general AI capabilities."
            )

    # ---------------------------------
    # CHAT MESSAGE DISPLAY
    # ---------------------------------

    st.markdown("### Conversation")

    if not st.session_state.messages:

        st.html("""
        <div style="
            background: #121d31;
            border: 1px dashed #475569;
            border-radius: 16px;
            padding: 30px 20px;
            text-align: center;
            margin: 15px 0;
        ">
            <div style="font-size: 35px;">✨</div>

            <div style="
                color: #f8fafc;
                font-size: 19px;
                font-weight: 700;
                margin-top: 12px;
            ">
                How can I help you today?
            </div>

            <div style="
                color: #94a3b8;
                font-size: 13px;
                margin-top: 8px;
            ">
                Start a conversation with your intelligent AI assistant.
            </div>
        </div>
        """)

    for message in st.session_state.messages:

        role = message["role"]

        avatar = "👤" if role == "user" else "✨"

        with st.chat_message(role, avatar=avatar):

            st.markdown(message["content"])

            sources = message.get("sources", [])

            if sources:

                with st.expander(
                    f"📚 View {len(sources)} Sources"
                ):

                    for index, source in enumerate(sources, start=1):

                        filename = source.get(
                            "filename",
                            "Unknown document"
                        )

                        score = source.get(
                            "score",
                            "N/A"
                        )

                        st.markdown(
                            f"**Source {index}:** {filename}"
                        )

                        st.caption(
                            f"Relevance score: {score}"
                        )

                        if source.get("text"):
                            st.write(source["text"])

                        if index < len(sources):
                            st.divider()

    # ---------------------------------
    # CHAT INPUT
    # ---------------------------------

    user_input = st.chat_input(
        "Message Aura AI...",
        key="aura_chat_input"
    )

    # ---------------------------------
    # PROCESS USER MESSAGE
    # ---------------------------------

    if user_input:

        # Generate conversation title
        if not st.session_state.messages:

            title = user_input.strip()

            if len(title) > 60:
                title = title[:57] + "..."

            update_conversation_title(
                st.session_state.active_conversation_id,
                title
            )

        # Save user message in session
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Save user message in database
        save_message(
            st.session_state.active_conversation_id,
            "user",
            user_input
        )

        # Display user message
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_input)

        sources = []

        # ---------------------------------
        # GENERATE AI RESPONSE
        # ---------------------------------

        with st.chat_message("assistant", avatar="✨"):

            with st.spinner("Aura AI is thinking..."):

                try:

                    history = st.session_state.messages[:-1]

                    if response_mode == "Knowledge Base (RAG)":

                        result = answer_with_rag(
                            question=user_input,
                            industry=industry_filter,
                            conversation_history=history
                        )

                        response = result["answer"]

                        sources = result.get(
                            "sources",
                            []
                        )

                    else:

                        response = chat_with_aura(
                            user_message=user_input,
                            conversation_history=history,
                            industry=industry_filter
                        )

                    st.markdown(response)

                    # Display retrieved sources
                    if sources:

                        with st.expander(
                            f"📚 View {len(sources)} Sources"
                        ):

                            for index, source in enumerate(
                                sources,
                                start=1
                            ):

                                filename = source.get(
                                    "filename",
                                    "Unknown document"
                                )

                                score = source.get(
                                    "score",
                                    "N/A"
                                )

                                st.markdown(
                                    f"**Source {index}:** {filename}"
                                )

                                st.caption(
                                    f"Relevance score: {score}"
                                )

                                if source.get("text"):
                                    st.write(source["text"])

                                if index < len(sources):
                                    st.divider()

                except Exception:

                    log_exception("Aura AI chat generation failed")

                    response = (
                        "Aura AI encountered an error while "
                        "processing your request. Please try again."
                    )

                    st.error(response)

        # ---------------------------------
        # SAVE ASSISTANT RESPONSE
        # ---------------------------------

        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "sources": sources
        })

        save_message(
            st.session_state.active_conversation_id,
            "assistant",
            response,
            sources=sources
        )

        # Refresh chat to display complete conversation
        st.rerun()





# =====================================
# PREMIUM KNOWLEDGE UPLOAD
# =====================================

elif page == "Knowledge Upload":

    st.markdown("""
        <div class="page-header">
            <div class="page-eyebrow">KNOWLEDGE MANAGEMENT</div>
            <h1>Knowledge Upload</h1>
            <p>Transform your documents into searchable AI knowledge.</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div style="
            background: linear-gradient(135deg, #172554, #1e3a8a);
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 24px;
            margin: 20px 0;
        ">
            <h3 style="color:#ffffff; margin:0;">
                <span style="color:#60a5fa;">✦</span>
                Build Your Knowledge Base
            </h3>
            <p style="color:#cbd5e1; margin-top:8px;">
                Upload business documents and let Aura AI process,
                organize and index their contents for intelligent retrieval.
            </p>
            <div style="color:#93c5fd; font-size:13px;">
                SUPPORTED FORMATS: PDF · DOCX · TXT · CSV · XLSX
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("### Document Configuration")

    col1, col2 = st.columns(2)

    with col1:

        industry = st.selectbox(
            "Select Document Industry",
            [
                "General",
                "Manufacturing",
                "Healthcare",
                "Finance",
                "Education",
                "Automotive",
                "Information Technology"
            ],
            key="upload_industry"
        )

    with col2:

        st.markdown("""
            <div style="
                background:#111827;
                border:1px solid #334155;
                border-radius:10px;
                padding:13px;
                margin-top:7px;
            ">
                <div style="color:#94a3b8;font-size:12px;">
                    PROCESSING ENGINE
                </div>
                <div style="color:#e2e8f0;font-weight:600;">
                    Aura AI · RAG Pipeline
                </div>
                <div style="color:#22c55e;font-size:12px;">
                    ● Ready for upload
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("### Select Your Document")

    uploaded_file = st.file_uploader(
        "Drag and drop your document here",
        type=["pdf", "docx", "txt", "csv", "xlsx"],
        key="knowledge_upload_file"
    )

    if uploaded_file is not None:

        file_size_mb = uploaded_file.size / (1024 * 1024)

        st.markdown(f"""
            <div style="
                background:#111827;
                border:1px solid #334155;
                border-radius:12px;
                padding:16px;
                margin:12px 0;
            ">
                <div style="color:#60a5fa;font-size:12px;">
                    SELECTED DOCUMENT
                </div>
                <div style="
                    color:#f1f5f9;
                    font-size:16px;
                    font-weight:600;
                    margin-top:6px;
                ">
                    {uploaded_file.name}
                </div>
                <div style="color:#94a3b8;font-size:12px;">
                    {file_size_mb:.2f} MB · {industry}
                </div>
            </div>
        """, unsafe_allow_html=True)

        if st.button(
            "✦ Process and Upload Document",
            use_container_width=True,
            type="primary"
        ):

            try:

                with st.spinner(
                    "Aura AI is extracting, chunking and indexing your document..."
                ):

                    result = ingest_uploaded_file(uploaded_file)

                    chunks = result["chunks"]

                    if not chunks:

                        raise ValueError(
                            "No document chunks were generated."
                        )

                    storage_result = store_document_chunks(
                        filename=result["filename"],
                        chunks=chunks,
                        industry=industry
                    )

                st.success(
                    "Document successfully processed and indexed!"
                )

                st.markdown("### Processing Results")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Words",
                    result["words"]
                )

                col2.metric(
                    "Characters",
                    result["characters"]
                )

                col3.metric(
                    "Indexed Chunks",
                    storage_result["chunks_stored"]
                )

                st.markdown("### Document Information")

                info_col1, info_col2 = st.columns(2)

                with info_col1:

                    st.write("**Filename**")
                    st.write(storage_result["filename"])

                    st.write("**Industry**")
                    st.write(storage_result["industry"])

                with info_col2:

                    st.write("**Status**")
                    st.write(storage_result["status"])

                    st.write("**Uploaded At**")
                    st.write(storage_result["uploaded_at"])

                with st.expander(
                    "View Extracted Text Preview"
                ):

                    st.text(result["text"][:5000])

            except Exception as error:

                st.error(
                    f"Document processing failed: {error}"
                )

    else:

        st.info(
            "Select a document to begin building your Aura AI knowledge base."
        )




# =====================================
# PREMIUM DOCUMENT LIBRARY
# =====================================

elif page == "Document Library":

    st.markdown("""
        <div class="page-header">
            <div class="page-eyebrow">KNOWLEDGE MANAGEMENT</div>
            <h1>Document Library</h1>
            <p>Manage, inspect and organize your indexed knowledge.</p>
        </div>
    """, unsafe_allow_html=True)

    col_header, col_refresh = st.columns([4, 1])

    with col_header:
        st.markdown("### Your Knowledge Repository")

    with col_refresh:
        if st.button("↻ Refresh", use_container_width=True):
            st.rerun()

    try:

        documents = get_all_documents()

        if documents:

            # =====================================
            # FILTERS
            # =====================================

            filter_col, search_col = st.columns([1, 2])

            industry_options = ["All Industries"] + sorted({
                doc["industry"]
                for doc in documents
            })

            with filter_col:

                selected_industry = st.selectbox(
                    "Filter by Industry",
                    industry_options,
                    key="library_industry"
                )

            with search_col:

                search_query = st.text_input(
                    "Search Documents",
                    placeholder="Search filename or industry...",
                    key="library_search"
                )

            filtered_documents = documents.copy()

            if selected_industry != "All Industries":

                filtered_documents = [
                    doc for doc in filtered_documents
                    if doc["industry"] == selected_industry
                ]

            if search_query.strip():

                query = search_query.strip().lower()

                filtered_documents = [
                    doc for doc in filtered_documents
                    if query in doc["filename"].lower()
                    or query in doc["industry"].lower()
                ]

            # =====================================
            # STATISTICS
            # =====================================

            total_documents = len(documents)

            total_chunks = sum(
                doc["total_chunks"]
                for doc in documents
            )

            filtered_chunks = sum(
                doc["total_chunks"]
                for doc in filtered_documents
            )

            st.markdown("### Repository Overview")

            metric1, metric2, metric3 = st.columns(3)

            metric1.metric(
                "Total Documents",
                total_documents
            )

            metric2.metric(
                "Indexed Chunks",
                total_chunks
            )

            metric3.metric(
                "Filtered Results",
                len(filtered_documents)
            )

            st.divider()

            # =====================================
            # DOCUMENT TABLE
            # =====================================

            st.markdown("### Stored Documents")

            if filtered_documents:

                st.caption(
                    f"{len(filtered_documents)} documents · "
                    f"{filtered_chunks} indexed chunks"
                )

                st.dataframe(
                    filtered_documents,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "filename": st.column_config.TextColumn(
                            "Document Name"
                        ),
                        "industry": st.column_config.TextColumn(
                            "Industry"
                        ),
                        "total_chunks": st.column_config.NumberColumn(
                            "Indexed Chunks"
                        ),
                        "uploaded_at": st.column_config.TextColumn(
                            "Uploaded At"
                        )
                    }
                )

                st.divider()

                # =====================================
                # DOCUMENT INSPECTOR
                # =====================================

                st.markdown("### Document Inspector")

                selected_details = st.selectbox(
                    "Choose a document to inspect",
                    filtered_documents,
                    format_func=lambda doc: (
                        f"{doc['filename']} ({doc['industry']})"
                    ),
                    key="document_details_select"
                )

                if st.button(
                    "View Indexed Chunks",
                    use_container_width=True
                ):

                    try:

                        chunks = get_document_chunks(
                            filename=selected_details["filename"],
                            industry=selected_details["industry"]
                        )

                        st.success(
                            f"Retrieved {len(chunks)} chunks."
                        )

                        for chunk in chunks:

                            with st.expander(
                                f"Chunk {chunk['chunk_index']}"
                            ):

                                st.write(chunk["text"])

                    except Exception as error:

                        st.error(
                            f"Unable to load document details: {error}"
                        )

                st.divider()

                # =====================================
                # DOCUMENT DELETION
                # =====================================

                st.markdown("### Document Management")

                st.warning(
                    "Deleting a document permanently removes its "
                    "indexed chunks from the knowledge base."
                )

                selected_document = st.selectbox(
                    "Select document to delete",
                    filtered_documents,
                    format_func=lambda doc: (
                        f"{doc['filename']} — {doc['industry']}"
                    ),
                    key="delete_document_select"
                )

                confirm_delete = st.checkbox(
                    "I understand that this action is permanent.",
                    key="confirm_document_delete"
                )

                if st.button(
                    "Delete Selected Document",
                    type="primary",
                    use_container_width=True,
                    disabled=not confirm_delete
                ):

                    try:

                        result = delete_document(
                            filename=selected_document["filename"],
                            industry=selected_document["industry"]
                        )

                        st.success(
                            f"Successfully deleted: {result['filename']}"
                        )

                        st.rerun()

                    except Exception as error:

                        st.error(
                            f"Document deletion failed: {error}"
                        )

            else:

                st.info(
                    "No matching documents found. "
                    "Try another search or industry filter."
                )

        else:

            st.markdown("""
                <div style="
                    background:#111827;
                    border:1px solid #334155;
                    border-radius:14px;
                    padding:35px;
                    text-align:center;
                ">
                    <div style="font-size:38px;">📚</div>
                    <h3 style="color:#f1f5f9;">
                        Your library is empty
                    </h3>
                    <p style="color:#94a3b8;">
                        Upload documents to start building your
                        Aura AI knowledge repository.
                    </p>
                </div>
            """, unsafe_allow_html=True)

    except Exception as error:

        st.error(
            f"Unable to load documents: {error}"
        )



# =====================================
# PREMIUM DOCUMENT Q&A
# =====================================

elif page == "Document Q&A":

    st.markdown("""
        <div class="page-header">
            <div class="page-eyebrow">INTELLIGENT DOCUMENT ASSISTANT</div>
            <h1>Document Q&A</h1>
            <p>Upload a document and explore its contents through natural conversation.</p>
        </div>
    """, unsafe_allow_html=True)

    # =====================================
    # SESSION STATE
    # =====================================

    if "file_qa_messages" not in st.session_state:
        st.session_state.file_qa_messages = []

    if "file_qa_name" not in st.session_state:
        st.session_state.file_qa_name = None

    # =====================================
    # DOCUMENT UPLOAD
    # =====================================

    st.markdown("### Select Your Document")

    uploaded_file = st.file_uploader(
        "Upload PDF, DOCX or TXT",
        type=["pdf", "docx", "txt"],
        key="file_qa_upload"
    )

    if uploaded_file is not None:

        if st.session_state.file_qa_name != uploaded_file.name:

            st.session_state.file_qa_messages = []
            st.session_state.file_qa_name = uploaded_file.name

        st.markdown(f"""
            <div style="
                background:#111827;
                border:1px solid #334155;
                border-radius:14px;
                padding:18px;
                margin:15px 0;
            ">
                <div style="color:#60a5fa;font-size:12px;">
                    ACTIVE DOCUMENT
                </div>
                <div style="
                    color:#f1f5f9;
                    font-size:17px;
                    font-weight:600;
                    margin-top:7px;
                ">
                    {uploaded_file.name}
                </div>
                <div style="color:#94a3b8;font-size:12px;">
                    {uploaded_file.size / (1024 * 1024):.2f} MB
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.caption(
            "Temporary document analysis. This file is not added "
            "to your permanent Aura AI knowledge base."
        )

        # =====================================
        # CHAT HEADER
        # =====================================

        chat_col, action_col = st.columns([4, 1])

        with chat_col:
            st.markdown("### Conversation")

        with action_col:

            if st.button(
                "Clear Chat",
                use_container_width=True
            ):

                st.session_state.file_qa_messages = []
                st.rerun()

        # =====================================
        # CHAT HISTORY
        # =====================================

        if not st.session_state.file_qa_messages:

            st.markdown("""
                <div style="
                    background:#111827;
                    border:1px dashed #475569;
                    border-radius:14px;
                    padding:25px;
                    text-align:center;
                    margin:15px 0;
                ">
                    <div style="font-size:32px;">✦</div>
                    <h4 style="color:#f1f5f9;">
                        Start a conversation
                    </h4>
                    <p style="color:#94a3b8;">
                        Ask Aura AI to summarize, explain or find
                        information inside your document.
                    </p>
                </div>
            """, unsafe_allow_html=True)

        for message in st.session_state.file_qa_messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        # =====================================
        # QUESTION INPUT
        # =====================================

        question = st.chat_input(
            "Ask anything about your document...",
            key="file_qa_question"
        )

        if question:

            st.session_state.file_qa_messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner(
                    "Aura AI is analyzing your document..."
                ):

                    try:

                        result = answer_from_uploaded_file(
                            filename=uploaded_file.name,
                            file_bytes=uploaded_file.getvalue(),
                            question=question,
                            conversation_history=(
                                st.session_state.file_qa_messages[:-1]
                            )
                        )

                        response = result["answer"]

                        st.markdown(response)

                        st.divider()

                        st.caption(
                            "Document characters analyzed: "
                            f"{result['document_characters']:,}"
                        )

                    except Exception:

                        log_exception(
                            f"Document Q&A failed for {uploaded_file.name}"
                        )

                        response = (
                            "Unable to answer your question. "
                            "Please check the document and try again."
                        )

                        st.error(response)

            st.session_state.file_qa_messages.append({
                "role": "assistant",
                "content": response
            })

    else:

        st.info(
            "Upload a PDF, DOCX or TXT document to begin."
        )




# =====================================
# PREMIUM INDUSTRY ANALYSIS
# =====================================

elif page == "Industry Analysis":

    st.markdown("""
        <div class="page-header">
            <div class="page-eyebrow">BUSINESS INTELLIGENCE</div>
            <h1>Industry Analysis</h1>
            <p>Explore datasets, discover patterns and generate actionable insights.</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("### Upload Your Dataset")

    uploaded_dataset = st.file_uploader(
        "Upload CSV or Excel dataset",
        type=["csv", "xlsx"],
        key="analysis_dataset"
    )

    if uploaded_dataset is not None:

        try:

            from src.data_analysis.analysis_service import (
                load_dataset,
                get_dataset_overview,
                get_descriptive_statistics,
                get_categorical_summary,
                get_data_quality_report,
                generate_interactive_chart
            )

            dataframe = load_dataset(uploaded_dataset)

            if dataframe.empty:
                st.warning("The uploaded dataset is empty.")
                st.stop()

            overview = get_dataset_overview(dataframe)

            quality = get_data_quality_report(dataframe)

            st.success("Dataset loaded successfully!")

            st.markdown("### Dataset Overview")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total Rows",
                overview["total_rows"]
            )

            col2.metric(
                "Total Columns",
                overview["total_columns"]
            )

            col3.metric(
                "Missing Cells",
                overview["missing_cells"]
            )

            col4.metric(
                "Duplicate Rows",
                overview["duplicate_rows"]
            )

            st.divider()

            # =====================================
            # DATA PREVIEW
            # =====================================

            st.markdown("### Dataset Preview")

            st.dataframe(
                dataframe.head(20),
                use_container_width=True
            )

            st.download_button(
                "Download Original Dataset",
                data=uploaded_dataset.getvalue(),
                file_name=uploaded_dataset.name,
                mime=uploaded_dataset.type or "application/octet-stream"
            )

            st.divider()

            # =====================================
            # DATA QUALITY
            # =====================================

            st.markdown("### Data Quality Assessment")

            quality_score = quality["quality_score"]

            quality_col1, quality_col2 = st.columns([1, 2])

            with quality_col1:

                st.metric(
                    "Data Quality Score",
                    f"{quality_score}%"
                )

                st.progress(
                    max(0.0, min(float(quality_score) / 100, 1.0))
                )

            with quality_col2:

                st.markdown("**Quality Insights**")

                if quality["insights"]:

                    for insight in quality["insights"]:
                        st.write(f"• {insight}")

                else:

                    st.info("No quality insights available.")

            st.divider()

            # =====================================
            # COLUMN INFORMATION
            # =====================================

            st.markdown("### Column Information")

            info_col1, info_col2 = st.columns(2)

            with info_col1:

                st.markdown("**Numerical Columns**")

                st.write(overview["numeric_columns"])

            with info_col2:

                st.markdown("**Categorical Columns**")

                st.write(overview["categorical_columns"])

            st.markdown("### Missing Values by Column")

            missing_dataframe = pd.DataFrame(
                list(overview["missing_by_column"].items()),
                columns=["Column", "Missing Values"]
            )

            st.dataframe(
                missing_dataframe,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # =====================================
            # DESCRIPTIVE STATISTICS
            # =====================================

            st.markdown("### Descriptive Statistics")

            statistics = get_descriptive_statistics(dataframe)

            if not statistics.empty:

                st.dataframe(
                    statistics,
                    use_container_width=True
                )

            else:

                st.info("No numerical columns available.")

            # =====================================
            # CATEGORICAL SUMMARY
            # =====================================

            st.markdown("### Categorical Summary")

            categorical_summary = get_categorical_summary(
                dataframe
            )

            if categorical_summary:

                st.json(categorical_summary)

            else:

                st.info("No categorical columns available.")

            st.divider()

            # =====================================
            # INTERACTIVE VISUALIZATION
            # =====================================

            st.markdown("### Interactive Data Visualization")

            st.caption(
                "Create interactive charts from your uploaded dataset."
            )

            chart_type = st.selectbox(
                "Chart Type",
                [
                    "Bar Chart",
                    "Line Chart",
                    "Scatter Plot",
                    "Histogram",
                    "Pie Chart"
                ],
                key="analysis_chart_type"
            )

            all_columns = dataframe.columns.tolist()

            numeric_columns = dataframe.select_dtypes(
                include="number"
            ).columns.tolist()

            x_column = st.selectbox(
                "X-axis / Category Column",
                all_columns,
                key="analysis_x_column"
            )

            y_column = None

            if chart_type in ["Line Chart", "Scatter Plot"]:

                if not numeric_columns:

                    st.warning(
                        "This chart requires at least one numerical column."
                    )

                else:

                    y_column = st.selectbox(
                        "Y-axis Column",
                        numeric_columns,
                        key="analysis_y_column"
                    )

            elif chart_type == "Bar Chart":

                use_y_column = st.checkbox(
                    "Use a numerical Y-axis",
                    key="analysis_bar_use_y"
                )

                if use_y_column:

                    if numeric_columns:

                        y_column = st.selectbox(
                            "Y-axis Column",
                            numeric_columns,
                            key="analysis_bar_y"
                        )

                    else:

                        st.warning(
                            "No numerical columns are available."
                        )

            elif chart_type == "Histogram":

                if not numeric_columns:

                    st.warning(
                        "Histogram requires a numerical column."
                    )

                else:

                    x_column = st.selectbox(
                        "Numerical Column",
                        numeric_columns,
                        key="analysis_histogram_column"
                    )

            elif chart_type == "Pie Chart":

                if not numeric_columns:

                    st.warning(
                        "Pie Chart requires a numerical column."
                    )

                else:

                    y_column = st.selectbox(
                        "Values Column",
                        numeric_columns,
                        key="analysis_pie_y"
                    )

            if st.button(
                "Generate Interactive Chart",
                type="primary",
                use_container_width=True,
                key="generate_analysis_chart"
            ):

                try:

                    figure = generate_interactive_chart(
                        dataframe=dataframe,
                        chart_type=chart_type,
                        x_column=x_column,
                        y_column=y_column
                    )

                    st.plotly_chart(
                        figure,
                        use_container_width=True
                    )

                    chart_html = figure.to_html(
                        full_html=True,
                        include_plotlyjs="cdn"
                    )

                    st.download_button(
                        "Download Interactive Chart",
                        data=chart_html,
                        file_name="aura_ai_analysis_chart.html",
                        mime="text/html"
                    )

                except Exception as chart_error:

                    st.error(
                        f"Chart generation failed: {chart_error}"
                    )

        except Exception as error:

            st.error(
                f"Dataset analysis failed: {error}"
            )

    else:

        st.markdown("""
            <div style="
                background:#111827;
                border:1px dashed #475569;
                border-radius:14px;
                padding:30px;
                text-align:center;
                margin-top:15px;
            ">
                <div style="font-size:38px;">📊</div>
                <h3 style="color:#f1f5f9;">
                    Ready for Data Intelligence
                </h3>
                <p style="color:#94a3b8;">
                    Upload a CSV or Excel dataset to explore
                    statistics, data quality and visualizations.
                </p>
            </div>
        """, unsafe_allow_html=True)


# =====================================
# HISTORY
# =====================================

elif page == "History":

    render_page_header(
        "Conversation History",
        "Search, revisit, manage and organize your previous AI conversations.",
        "🕘"
    )

    # Reopen conversation callback
    def reopen_conversation(conversation_id):

        st.session_state.active_conversation_id = conversation_id

        st.session_state.messages = get_conversation_messages(
            conversation_id
        )

        st.session_state["active_page"] = "AI Chat"
        st.session_state["sidebar_page"] = "AI Chat"

    try:

        # =====================================
        # SEARCH CONTROLS
        # =====================================

        render_section_title(
            "Find Conversations",
            "Search saved conversations or search within previous messages."
        )

        search_col, message_col = st.columns(2)

        with search_col:

            search_query = st.text_input(
                "Conversation Search",
                placeholder="Search by conversation title...",
                key="conversation_search"
            )

        with message_col:

            message_search = st.text_input(
                "Message Search",
                placeholder="Search words inside messages...",
                key="message_search"
            )

        # =====================================
        # LOAD CONVERSATIONS
        # =====================================

        if search_query.strip():

            conversations = search_conversations(search_query)

        else:

            conversations = get_all_conversations()

        total_conversations = len(get_all_conversations())

        # =====================================
        # OVERVIEW METRICS
        # =====================================

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric(
                "Total Conversations",
                total_conversations
            )

        with metric2:
            st.metric(
                "Matching Conversations",
                len(conversations)
            )

        with metric3:
            st.metric(
                "Search Status",
                "Active" if search_query.strip() or message_search.strip()
                else "All Records"
            )

        st.divider()

        # =====================================
        # MESSAGE SEARCH RESULTS
        # =====================================

        if message_search.strip():

            render_section_title(
                "Message Search Results",
                "Matching messages from your saved conversations."
            )

            message_results = search_conversation_messages(
                message_search
            )

            if message_results:

                st.success(
                    f"Found {len(message_results)} matching messages."
                )

                for index, result in enumerate(message_results):

                    with st.expander(
                        f"💬 {result['conversation_title']} — "
                        f"{result['role'].capitalize()}"
                    ):

                        st.caption(
                            f"Conversation ID: {result['conversation_id']}"
                        )

                        st.caption(
                            f"Date: {result['created_at']}"
                        )

                        st.markdown(result["content"])

                        st.button(
                            "↗️ Open Conversation",
                            key=(
                                f"open_message_{index}_"
                                f"{result['conversation_id']}"
                            ),
                            on_click=reopen_conversation,
                            args=(result["conversation_id"],)
                        )

            else:

                st.info("No matching messages found.")

            st.divider()

        # =====================================
        # SAVED CONVERSATIONS
        # =====================================

        render_section_title(
            "Your Conversations",
            "Open and manage your previously saved AI conversations."
        )

        if not conversations:

            st.info(
                "No conversations found. Start a new AI Chat to create one."
            )

        else:

            st.caption(
                f"Showing {len(conversations)} conversations."
            )

            for conversation in conversations:

                conversation_id = conversation["id"]

                with st.expander(
                    f"💬 {conversation['title']}  ·  "
                    f"Conversation #{conversation_id}"
                ):

                    # =====================================
                    # CONVERSATION DETAILS
                    # =====================================

                    detail_col1, detail_col2 = st.columns(2)

                    with detail_col1:

                        st.caption(
                            f"Created: {conversation['created_at']}"
                        )

                    with detail_col2:

                        st.caption(
                            f"Last Updated: {conversation['updated_at']}"
                        )

                    st.divider()

                    # =====================================
                    # CONVERSATION MESSAGES
                    # =====================================

                    messages = get_conversation_messages(
                        conversation_id
                    )

                    if messages:

                        for message in messages:

                            with st.chat_message(message["role"]):

                                st.markdown(message["content"])

                                sources = message.get("sources", [])

                                if sources:

                                    with st.expander("📚 View Sources"):

                                        for source in sources:

                                            st.write(
                                                f"- {source.get('filename', 'Unknown document')} "
                                                f"(Score: {source.get('score', 'N/A')})"
                                            )

                    else:

                        st.info(
                            "This conversation does not contain messages."
                        )

                    st.divider()

                    # =====================================
                    # REOPEN CONVERSATION
                    # =====================================

                    st.button(
                        "↗️ Reopen Conversation",
                        key=f"reopen_{conversation_id}",
                        use_container_width=True,
                        on_click=reopen_conversation,
                        args=(conversation_id,)
                    )

                    # =====================================
                    # RENAME CONVERSATION
                    # =====================================

                    st.markdown("**Rename Conversation**")

                    new_title = st.text_input(
                        "Conversation Title",
                        value=conversation["title"],
                        key=f"rename_title_{conversation_id}"
                    )

                    if st.button(
                        "✏️ Save New Title",
                        key=f"save_title_{conversation_id}"
                    ):

                        if new_title.strip():

                            success = update_conversation_title(
                                conversation_id,
                                new_title.strip()
                            )

                            if success:

                                st.success(
                                    "Conversation title updated successfully!"
                                )

                                st.rerun()

                            else:

                                st.warning(
                                    "Unable to update conversation title."
                                )

                        else:

                            st.warning(
                                "Conversation title cannot be empty."
                            )

                    st.divider()

                    # =====================================
                    # DELETE CONVERSATION
                    # =====================================

                    st.markdown("**Delete Conversation**")

                    confirm_delete = st.checkbox(
                        "I confirm that I want to permanently delete this conversation.",
                        key=f"confirm_delete_{conversation_id}"
                    )

                    if st.button(
                        "🗑️ Delete Conversation",
                        key=f"delete_conversation_{conversation_id}",
                        disabled=not confirm_delete
                    ):

                        result = delete_conversation(
                            conversation_id
                        )

                        if result["status"] == "success":

                            if (
                                st.session_state.get(
                                    "active_conversation_id"
                                ) == conversation_id
                            ):

                                st.session_state.active_conversation_id = None
                                st.session_state.messages = []

                            st.success(result["message"])

                            st.rerun()

                        else:

                            st.warning(result["message"])

    except Exception as error:

        log_exception("Chat history loading failed")

        st.error(
            f"Unable to load chat history: {error}"
        )
