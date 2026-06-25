"""
To-Do-List 待办事项备忘录
功能: 四象限任务管理，支持优先级标签和完成状态
"""
import streamlit as st

st.set_page_config(page_title="To-Do-List 备忘录", page_icon="📝", layout="wide")

st.markdown("<h1 style='text-align: center;'>📝 To-Do-List 待办事项备忘录</h1>", unsafe_allow_html=True)
st.markdown("---")

PRIORITY_CONFIG = {
    "高": {"color": "#ef4444", "bg_color": "#fef2f2", "border": "2px solid #ef4444"},
    "中": {"color": "#eab308", "bg_color": "#fefce8", "border": "2px solid #eab308"},
    "低": {"color": "#22c55e", "bg_color": "#f0fdf4", "border": "2px solid #22c55e"},
}

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "task_id_counter" not in st.session_state:
    st.session_state.task_id_counter = 0

def add_task(title, priority, quadrant):
    st.session_state.task_id_counter += 1
    st.session_state.tasks.append({
        "id": st.session_state.task_id_counter,
        "title": title,
        "priority": priority,
        "quadrant": quadrant,
        "completed": False
    })

def mark_complete(task_id):
    for task in st.session_state.tasks:
        if task["id"] == task_id and not task["completed"]:
            task["completed"] = True
            break

show_sidebar = st.sidebar.checkbox("📋 添加任务", value=True)

if show_sidebar:
    with st.sidebar:
        st.subheader("添加新任务")
        
        task_title = st.text_input("任务内容", placeholder="请输入任务...")
        task_priority = st.selectbox("优先级", ["高", "中", "低"])
        task_quadrant = st.selectbox("四象限分类", ["重要紧急", "重要不紧急", "紧急不重要", "不重要不紧急"])
        
        if st.button("添加任务"):
            if task_title.strip():
                add_task(task_title.strip(), task_priority, task_quadrant)
                st.success("✅ 任务添加成功！")
            else:
                st.warning("⚠️ 请输入任务内容")
        
        st.markdown("---")
        st.subheader("统计")
        total_tasks = len(st.session_state.tasks)
        completed_tasks = sum(1 for t in st.session_state.tasks if t["completed"])
        st.write(f"总任务数: {total_tasks}")
        st.write(f"已完成: {completed_tasks}")
        st.write(f"待完成: {total_tasks - completed_tasks}")

        if st.button("清空已完成任务", key="clear_completed"):
            st.session_state.tasks = [t for t in st.session_state.tasks if not t["completed"]]
            st.success("✅ 已清空完成任务")
            st.rerun()

st.subheader("📊 四象限坐标轴分类")

coordinate_html = """
<div style='position: relative; width: 100%; height: 500px; margin: 20px 0;'>
    <div style='position: absolute; left: 50%; top: 0; bottom: 0; width: 2px; background: #374151; transform: translateX(-50%); z-index: 10;'></div>
    <div style='position: absolute; left: 50%; top: 10px; transform: translateX(-50%); background: #374151; color: white; padding: 4px 12px; border-radius: 4px; font-weight: bold; font-size: 14px; z-index: 11;'>重要</div>
    <div style='position: absolute; left: 50%; top: 4px; width: 0; height: 0; border-left: 6px solid transparent; border-right: 6px solid transparent; border-bottom: 10px solid #374151; transform: translateX(-50%); z-index: 11;'></div>
    
    <div style='position: absolute; left: 0; right: 0; top: 50%; height: 2px; background: #374151; transform: translateY(-50%); z-index: 10;'></div>
    <div style='position: absolute; right: 10px; top: 50%; transform: translateY(-50%); background: #374151; color: white; padding: 4px 12px; border-radius: 4px; font-weight: bold; font-size: 14px; z-index: 11;'>紧急</div>
    <div style='position: absolute; right: 4px; top: 50%; width: 0; height: 0; border-top: 6px solid transparent; border-bottom: 6px solid transparent; border-left: 10px solid #374151; transform: translateY(-50%); z-index: 11;'></div>
    
    <div style='position: absolute; left: 0; top: 0; width: 50%; height: 50%; padding: 15px; box-sizing: border-box;'>
        <div style='background: rgba(59, 130, 246, 0.1); border: 2px solid #3b82f6; border-radius: 12px; padding: 12px; height: 100%; overflow-y: auto;'>
            <h3 style='color: #3b82f6; margin-top: 0; text-align: center;'>重要不紧急</h3>
            <div id='quadrant-important-not-urgent' style='margin-top: 10px;'></div>
        </div>
    </div>
    
    <div style='position: absolute; right: 0; top: 0; width: 50%; height: 50%; padding: 15px; box-sizing: border-box;'>
        <div style='background: rgba(239, 68, 68, 0.1); border: 2px solid #ef4444; border-radius: 12px; padding: 12px; height: 100%; overflow-y: auto;'>
            <h3 style='color: #ef4444; margin-top: 0; text-align: center;'>重要紧急</h3>
            <div id='quadrant-important-urgent' style='margin-top: 10px;'></div>
        </div>
    </div>
    
    <div style='position: absolute; left: 0; bottom: 0; width: 50%; height: 50%; padding: 15px; box-sizing: border-box;'>
        <div style='background: rgba(107, 114, 128, 0.1); border: 2px solid #6b7280; border-radius: 12px; padding: 12px; height: 100%; overflow-y: auto;'>
            <h3 style='color: #6b7280; margin-top: 0; text-align: center;'>不重要不紧急</h3>
            <div id='quadrant-not-important-not-urgent' style='margin-top: 10px;'></div>
        </div>
    </div>
    
    <div style='position: absolute; right: 0; bottom: 0; width: 50%; height: 50%; padding: 15px; box-sizing: border-box;'>
        <div style='background: rgba(249, 115, 22, 0.1); border: 2px solid #f97316; border-radius: 12px; padding: 12px; height: 100%; overflow-y: auto;'>
            <h3 style='color: #f97316; margin-top: 0; text-align: center;'>紧急不重要</h3>
            <div id='quadrant-urgent-not-important' style='margin-top: 10px;'></div>
        </div>
    </div>
</div>
"""

st.html(coordinate_html)

important_urgent_tasks = [t for t in st.session_state.tasks if t["quadrant"] == "重要紧急"]
important_not_urgent_tasks = [t for t in st.session_state.tasks if t["quadrant"] == "重要不紧急"]
urgent_not_important_tasks = [t for t in st.session_state.tasks if t["quadrant"] == "紧急不重要"]
not_important_not_urgent_tasks = [t for t in st.session_state.tasks if t["quadrant"] == "不重要不紧急"]

col1, col2 = st.columns(2)

with col1:
    st.subheader("重要不紧急")
    if not important_not_urgent_tasks:
        st.write("暂无任务")
    for task in important_not_urgent_tasks:
        config = PRIORITY_CONFIG[task["priority"]]
        if task["completed"]:
            border_style = "2px solid #9ca3af"
            text_style = "text-decoration: line-through; color: #9ca3af;"
            bg_color = "#f3f4f6"
            btn_disabled = True
            btn_color = "#9ca3af"
            btn_text = "已完成"
        else:
            border_style = config["border"]
            text_style = f"color: {config['color']};"
            bg_color = config["bg_color"]
            btn_disabled = False
            btn_color = config["color"]
            btn_text = task['title'][:4] + "..." if len(task['title']) > 4 else task['title']
        
        task_col, btn_col = st.columns([4, 1])
        with task_col:
            st.markdown(f"""
            <div style='border: {border_style}; border-radius: 8px; padding: 8px; background-color: {bg_color};'>
                <div style='{text_style}; font-size: 14px;'>{task['title']}</div>
                <div style='font-size: 11px; margin-top: 2px;'>
                    <span style='display: inline-block; padding: 1px 6px; border-radius: 3px; background-color: rgba(0,0,0,0.05);'>
                        优先级: {task['priority']}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with btn_col:
            st.button(btn_text, key=f"btn_important_not_urgent_{task['id']}", 
                     disabled=btn_disabled,
                     help="点击标记完成",
                     on_click=mark_complete,
                     args=(task["id"],))

with col2:
    st.subheader("重要紧急")
    if not important_urgent_tasks:
        st.write("暂无任务")
    for task in important_urgent_tasks:
        config = PRIORITY_CONFIG[task["priority"]]
        if task["completed"]:
            border_style = "2px solid #9ca3af"
            text_style = "text-decoration: line-through; color: #9ca3af;"
            bg_color = "#f3f4f6"
            btn_disabled = True
            btn_text = "已完成"
        else:
            border_style = config["border"]
            text_style = f"color: {config['color']};"
            bg_color = config["bg_color"]
            btn_disabled = False
            btn_text = task['title'][:4] + "..." if len(task['title']) > 4 else task['title']
        
        task_col, btn_col = st.columns([4, 1])
        with task_col:
            st.markdown(f"""
            <div style='border: {border_style}; border-radius: 8px; padding: 8px; background-color: {bg_color};'>
                <div style='{text_style}; font-size: 14px;'>{task['title']}</div>
                <div style='font-size: 11px; margin-top: 2px;'>
                    <span style='display: inline-block; padding: 1px 6px; border-radius: 3px; background-color: rgba(0,0,0,0.05);'>
                        优先级: {task['priority']}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with btn_col:
            st.button(btn_text, key=f"btn_important_urgent_{task['id']}", 
                     disabled=btn_disabled,
                     help="点击标记完成",
                     on_click=mark_complete,
                     args=(task["id"],))

col3, col4 = st.columns(2)

with col3:
    st.subheader("不重要不紧急")
    if not not_important_not_urgent_tasks:
        st.write("暂无任务")
    for task in not_important_not_urgent_tasks:
        config = PRIORITY_CONFIG[task["priority"]]
        if task["completed"]:
            border_style = "2px solid #9ca3af"
            text_style = "text-decoration: line-through; color: #9ca3af;"
            bg_color = "#f3f4f6"
            btn_disabled = True
            btn_text = "已完成"
        else:
            border_style = config["border"]
            text_style = f"color: {config['color']};"
            bg_color = config["bg_color"]
            btn_disabled = False
            btn_text = task['title'][:4] + "..." if len(task['title']) > 4 else task['title']
        
        task_col, btn_col = st.columns([4, 1])
        with task_col:
            st.markdown(f"""
            <div style='border: {border_style}; border-radius: 8px; padding: 8px; background-color: {bg_color};'>
                <div style='{text_style}; font-size: 14px;'>{task['title']}</div>
                <div style='font-size: 11px; margin-top: 2px;'>
                    <span style='display: inline-block; padding: 1px 6px; border-radius: 3px; background-color: rgba(0,0,0,0.05);'>
                        优先级: {task['priority']}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with btn_col:
            st.button(btn_text, key=f"btn_not_important_not_urgent_{task['id']}", 
                     disabled=btn_disabled,
                     help="点击标记完成",
                     on_click=mark_complete,
                     args=(task["id"],))

with col4:
    st.subheader("紧急不重要")
    if not urgent_not_important_tasks:
        st.write("暂无任务")
    for task in urgent_not_important_tasks:
        config = PRIORITY_CONFIG[task["priority"]]
        if task["completed"]:
            border_style = "2px solid #9ca3af"
            text_style = "text-decoration: line-through; color: #9ca3af;"
            bg_color = "#f3f4f6"
            btn_disabled = True
            btn_text = "已完成"
        else:
            border_style = config["border"]
            text_style = f"color: {config['color']};"
            bg_color = config["bg_color"]
            btn_disabled = False
            btn_text = task['title'][:4] + "..." if len(task['title']) > 4 else task['title']
        
        task_col, btn_col = st.columns([4, 1])
        with task_col:
            st.markdown(f"""
            <div style='border: {border_style}; border-radius: 8px; padding: 8px; background-color: {bg_color};'>
                <div style='{text_style}; font-size: 14px;'>{task['title']}</div>
                <div style='font-size: 11px; margin-top: 2px;'>
                    <span style='display: inline-block; padding: 1px 6px; border-radius: 3px; background-color: rgba(0,0,0,0.05);'>
                        优先级: {task['priority']}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with btn_col:
            st.button(btn_text, key=f"btn_urgent_not_important_{task['id']}", 
                     disabled=btn_disabled,
                     help="点击标记完成",
                     on_click=mark_complete,
                     args=(task["id"],))