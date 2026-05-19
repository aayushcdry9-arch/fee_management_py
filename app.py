@app.route("/student/<int:student_id>/pending-bill/current-month")
def pending_bill_current_month(student_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cur.fetchone()
    if student is None:
        conn.close()
        return "Student not found", 404

    cur.execute("""
        SELECT id, amount, paid_date, status, description
        FROM fees
        WHERE student_id = ?
          AND status = 'UNPAID'
          AND strftime('%Y-%m', paid_date) = strftime('%Y-%m', 'now')
        ORDER BY paid_date ASC, id ASC
    """, (student_id,))
    pending_fees = cur.fetchall()

    total_pending = sum([row["amount"] for row in pending_fees]) if pending_fees else 0

    conn.close()

    school_info = {
        "name": "ABC Secondary School",
        "address": "Putalisadak, Kathmandu",
        "phone": "01-1234567",
        "email": "info@abcschool.edu.np"
    }

    return render_template(
        "pending_bill.html",
        student=student,
        pending_fees=pending_fees,
        total_pending=total_pending,
        school=school_info,
        mode="month"
    )