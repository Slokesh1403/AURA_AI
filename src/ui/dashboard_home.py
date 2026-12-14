
import html
import streamlit as st


def navigate_to_page(page):
    st.session_state["active_page"] = page
    st.session_state["sidebar_page"] = page


def _get_value(item, *keys):
    """Safely retrieve a value from a dictionary or object."""

    if isinstance(item, dict):
        for key in keys:
            if item.get(key):
                return str(item[key])

    for key in keys:
        value = getattr(item, key, None)
        if value:
            return str(value)

    return "Untitled"


def _render_stat_card(label, value, description, icon, accent):

    st.html(f"""
    <div style="
        background: linear-gradient(145deg, #18243a, #111b2e);
        border: 1px solid #26354d;
        border-radius: 16px;
        padding: 21px;
        min-height: 145px;
    ">
        <div style="
            display: flex;
            justify-content: space-between;
            align-items: center;
        ">
            <span style="color:#94a3b8;font-size:13px;">
                {html.escape(label)}
            </span>
            <span style="font-size:22px;">{icon}</span>
        </div>

        <div style="
            color:#f8fafc;
            font-size:32px;
            font-weight:750;
            margin-top:15px;
        ">
            {html.escape(str(value))}
        </div>

        <div style="
            color:{accent};
            font-size:12px;
            margin-top:5px;
        ">
            {html.escape(description)}
        </div>
    </div>
    """)


def render_dashboard_home(documents=None, conversations=None):

    documents = documents or []
    conversations = conversations or []

    st.html("""
    <div style="
        background:
            radial-gradient(circle at 85% 20%, #49318b 0%, transparent 35%),
            linear-gradient(120deg, #171b35, #172c49);
        border: 1px solid #39466b;
        border-radius: 20px;
        padding: 32px;
        margin-bottom: 25px;
    ">
        <div style="
            color:#c4b5fd;
            font-size:12px;
            font-weight:700;
            letter-spacing:1.5px;
        ">
            YOUR INTELLIGENT WORKSPACE
        </div>

        <div style="
            color:#ffffff;
            font-size:32px;
            font-weight:800;
            margin-top:12px;
        ">
            Welcome to Aura AI ✨
        </div>

        <div style="
            color:#cbd5e1;
            font-size:14px;
            margin-top:10px;
            max-width:650px;
            line-height:1.7;
        ">
            Your multi-industry AI workspace for intelligent conversations,
            document knowledge, data analysis and AI-powered insights.
        </div>
    </div>
    """)

    st.markdown("### Workspace Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        _render_stat_card(
            "Knowledge Documents",
            len(documents),
            "Documents in your library",
            "📚",
            "#a78bfa"
        )

    with col2:
        _render_stat_card(
            "Conversations",
            len(conversations),
            "Saved chat sessions",
            "💬",
            "#60a5fa"
        )

    with col3:
        _render_stat_card(
            "AI Modules",
            6,
            "Available workspace modules",
            "⚡",
            "#34d399"
        )

    st.markdown("### Quick Actions")
    st.caption("Open a module to continue working.")

    actions = [
        ("💬", "AI Chat", "Chat with Aura AI"),
        ("📤", "Knowledge Upload", "Add documents"),
        ("📚", "Document Library", "Manage knowledge"),
        ("📄", "Document Q&A", "Ask about a file"),
        ("📊", "Industry Analysis", "Analyze datasets"),
        ("🕘", "History", "View conversations"),
    ]

    for start in range(0, len(actions), 3):

        columns = st.columns(3)

        for column, action in zip(
            columns,
            actions[start:start + 3]
        ):

            icon, page, description = action

            with column:
                with st.container(border=True):
                    st.markdown(f"#### {icon} {page}")
                    st.caption(description)

                    st.button(
                        f"Open {page}",
                        key=f"quick_action_{page}",
                        use_container_width=True,
                        on_click=navigate_to_page,
                        args=(page,)
                    )

    st.markdown("### Recent Activity")

    if not documents and not conversations:
        st.info(
            "Your workspace is ready. Upload a document or start "
            "an AI conversation to see activity here."
        )

    else:

        recent_documents = list(reversed(documents[-5:]))
        recent_conversations = list(reversed(conversations[-5:]))

        left, right = st.columns(2)

        with left:
            st.markdown("#### 📚 Recent Documents")

            if recent_documents:
                for document in recent_documents:
                    name = _get_value(
                        document,
                        "filename",
                        "file_name",
                        "name"
                    )
                    st.markdown(f"- {name}")
            else:
                st.caption("No documents uploaded yet.")

        with right:
            st.markdown("#### 💬 Recent Conversations")

            if recent_conversations:
                for conversation in recent_conversations:
                    title = _get_value(
                        conversation,
                        "conversation_title",
                        "title",
                        "name"
                    )
                    st.markdown(f"- {title}")
            else:
                st.caption("No conversations created yet.")

    st.divider()

    st.caption(
        "✨ Aura AI | Intelligent Multi-Industry AI Assistant"
    )
