import os
import pandas as pd
import matplotlib.pyplot as plt
from task_manager import FILE_NAME, initialize_storage


def generate_productivity_report():
    """Analyzes productivity data using Pandas and saves visual charts."""
    initialize_storage()
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("\n[INFO] No task records available to analyze.")
        return

    df["estimated_mins"] = pd.to_numeric(df["estimated_mins"], errors="coerce").fillna(0)

    total_tasks = len(df)
    completed_df = df[df["status"] == "Completed"]
    pending_df = df[df["status"] == "Pending"]

    completed_count = len(completed_df)
    pending_count = len(pending_df)
    completion_rate = (completed_count / total_tasks) * 100
    total_time_invested = completed_df["estimated_mins"].sum()
    avg_task_duration = df["estimated_mins"].mean()

    print("\n" + "=" * 50)
    print("        PRODUCTIVITY ANALYTICS SUMMARY")
    print("=" * 50)
    print(f"Total Tasks Recorded     : {total_tasks}")
    print(f"Completed Tasks          : {completed_count}")
    print(f"Pending Tasks            : {pending_count}")
    print(f"Overall Completion Rate  : {completion_rate:.2f}%")
    print(f"Total Productive Time    : {int(total_time_invested)} mins")
    print(f"Average Task Duration    : {avg_task_duration:.1f} mins")

    print("\n--- Breakdown by Category ---")
    cat_summary = df.groupby(["category", "status"]).size().unstack(fill_value=0)
    print(cat_summary)

    print("\n--- Breakdown by Priority ---")
    prio_summary = df.groupby(["priority", "status"]).size().unstack(fill_value=0)
    print(prio_summary)
    print("=" * 50)

    os.makedirs("charts", exist_ok=True)

    # Visualization 1: Stacked Bar Chart of Tasks by Category
    ax1 = cat_summary.plot(
        kind="bar", stacked=True, color=["#2E7D32", "#EF6C00"], figsize=(8, 5)
    )
    plt.title("Task Completion Status by Category", fontsize=13, fontweight="bold")
    plt.xlabel("Category", fontsize=11)
    plt.ylabel("Number of Tasks", fontsize=11)
    plt.xticks(rotation=0)
    plt.legend(title="Status")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("charts/category_breakdown.png", dpi=150)
    plt.close()

    # Visualization 2: Daily Task Completion Trend Line Chart
    valid_completed = completed_df.dropna(subset=["completed_date"])
    if not valid_completed.empty:
        daily_trend = valid_completed.groupby("completed_date").size()
        plt.figure(figsize=(8, 4.5))
        daily_trend.plot(kind="line", marker="o", linewidth=2.5, color="#1565C0")
        plt.title("Daily Task Completion Trend", fontsize=13, fontweight="bold")
        plt.xlabel("Completion Date", fontsize=11)
        plt.ylabel("Tasks Completed", fontsize=11)
        plt.ylim(0, max(daily_trend.values) + 1)
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig("charts/completion_trend.png", dpi=150)
        plt.close()

    # Visualization 3: Time Allocation Pie Chart by Category
    time_by_cat = df.groupby("category")["estimated_mins"].sum()
    plt.figure(figsize=(6.5, 6.5))
    time_by_cat.plot(
        kind="pie", autopct="%1.1f%%", startangle=140,
        colors=["#42A5F5", "#66BB6A", "#FFA726", "#AB47BC"]
    )
    plt.title("Estimated Time Allocation by Category", fontsize=13, fontweight="bold")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("charts/time_allocation.png", dpi=150)
    plt.close()

    print("\n[SUCCESS] 3 charts saved in './charts/' folder:")
    print("  1. charts/category_breakdown.png")
    print("  2. charts/completion_trend.png")
    print("  3. charts/time_allocation.png")