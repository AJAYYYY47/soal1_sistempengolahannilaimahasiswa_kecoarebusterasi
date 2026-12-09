import os

# === 1. KONSTANTA & LIST WAJIB ===
# Bobot nilai akhir & batas kehadiran (ubah di sini saat demo)
ASSIGNMENT_WEIGHT = 0.20
MIDTERM_WEIGHT = 0.30
FINAL_EXAM_WEIGHT = 0.50
TOTAL_MEETINGS = 14
MIN_ATTENDANCE = 11

# Lokasi file .txt di folder yang sama dengan skrip
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_mahasiswa.txt")

# List huruf mutu, batas bawah, dan penghitung distribusi nilai
grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]
grade_count = [0, 0, 0, 0, 0, 0, 0, 0, 0]


# === 2. DATA AWAL & FILE .TXT ===
def get_default_students():
    """Return initial student list as specified in Bagian C."""
    return [
        ["2531001", "Andi", 80, 75, 88, 14],
        ["2531002", "Siti", 90, 85, 92, 13],
        ["2531003", "Budi", 70, 60, 55, 12],
        ["2531004", "Rina", 85, 78, 80, 9],
        ["2531005", "Dewi", 60, 50, 40, 14],
        ["2531006", "Yoga", 75, 82, 70, 11],
    ]


def load_students(filepath):
    """Load students from .txt file if it exists; otherwise use default data."""
    if not os.path.exists(filepath):
        return get_default_students()

    loaded_students = []
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split("|")
            if len(parts) != 6:
                continue
            npm = parts[0].strip()
            name = parts[1].strip()
            try:
                assignment = int(float(parts[2])) if float(parts[2]).is_integer() else float(parts[2])
                midterm = int(float(parts[3])) if float(parts[3]).is_integer() else float(parts[3])
                final_exam = int(float(parts[4])) if float(parts[4]).is_integer() else float(parts[4])
                attendance = int(parts[5])
            except ValueError:
                continue
            loaded_students.append([npm, name, assignment, midterm, final_exam, attendance])

    return loaded_students


def save_students(filepath, students):
    """Save all student records to a .txt file."""
    with open(filepath, "w", encoding="utf-8") as file:
        for student in students:
            row = f"{student[0]}|{student[1]}|{student[2]}|{student[3]}|{student[4]}|{student[5]}\n"
            file.write(row)


# === 3. VALIDASI INPUT ===
# Loop ulang sampai user memasukkan angka valid sesuai rentang (anti-crash)
def get_valid_number(prompt, min_val, max_val, is_float=False):
    """Prompt user for a valid number within [min_val, max_val] without crashing."""
    while True:
        raw_input = input(prompt).strip()
        try:
            value = float(raw_input) if is_float else int(raw_input)
        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")
            continue

        if value < min_val or value > max_val:
            print(f"Nilai harus berada di antara {min_val} sampai {max_val}.")
            continue

        return value


def find_student_index_by_npm(students, npm):
    """Return index of student with matching NPM, or -1 if not found."""
    target = npm.strip()
    for index, student in enumerate(students):
        if student[0] == target:
            return index
    return -1


def get_valid_npm(students):
    """Prompt until user enters a unique 7-digit numeric NPM."""
    while True:
        npm = input("Masukkan NPM (7 digit angka): ").strip()
        if len(npm) != 7 or not npm.isdigit():
            print("NPM harus terdiri dari tepat 7 digit angka.")
            continue
        if find_student_index_by_npm(students, npm) != -1:
            print(f"NPM {npm} sudah terdaftar! Gunakan NPM lain.")
            continue
        return npm


def get_non_empty_text(prompt):
    """Prompt until user enters non-empty text."""
    while True:
        text = input(prompt).strip()
        if not text:
            print("Input tidak boleh kosong!")
            continue
        return text


# === 4. LOGIKA PERHITUNGAN ===
def calculate_final_score(assignment, midterm, final_exam):
    """Calculate weighted final score rounded to 2 decimal places."""
    score = (
        ASSIGNMENT_WEIGHT * assignment
        + MIDTERM_WEIGHT * midterm
        + FINAL_EXAM_WEIGHT * final_exam
    )
    return round(score, 2)


def determine_grade(final_score, attendance):
    """
    Determine base grade, display grade, and pass/fail status.
    Attendance is checked first before score-based grade thresholds.
    """
    # Cek kehadiran dulu sebelum menentukan huruf mutu dari nilai
    if attendance < MIN_ATTENDANCE:
        return "E", "E (kehadiran)", "TIDAK LULUS"

    # Urutan if/elif harus menurun dari batas tertinggi (85) ke terendah (45)
    if final_score >= grade_limits[0]:
        base_grade = grade_names[0]
    elif final_score >= grade_limits[1]:
        base_grade = grade_names[1]
    elif final_score >= grade_limits[2]:
        base_grade = grade_names[2]
    elif final_score >= grade_limits[3]:
        base_grade = grade_names[3]
    elif final_score >= grade_limits[4]:
        base_grade = grade_names[4]
    elif final_score >= grade_limits[5]:
        base_grade = grade_names[5]
    elif final_score >= grade_limits[6]:
        base_grade = grade_names[6]
    elif final_score >= grade_limits[7]:
        base_grade = grade_names[7]
    else:
        base_grade = grade_names[8]

    status = "TIDAK LULUS" if base_grade in ("D", "E") else "LULUS"
    return base_grade, base_grade, status


# === 5. FITUR MENU ===
def show_menu():
    """Display main application menu."""
    print("\n=== SISTEM PENGOLAHAN NILAI MAHASISWA ===")
    print("1. Lihat daftar nilai")
    print("2. Tambah mahasiswa")
    print("3. Ubah nilai mahasiswa")
    print("4. Cari mahasiswa")
    print("5. Statistik kelas")
    print("6. Peringkat 3 besar")
    print("7. Hapus mahasiswa (Bonus)")
    print("0. Keluar")


def display_student_table(student_list):
    """Print formatted table of students with calculated final score and grade."""
    if not student_list:
        print("\nData mahasiswa masih kosong.")
        return

    print("\n" + "-" * 80)
    print(
        f"{'NPM':<9} {'Nama':<14} {'Tugas':>5} {'UTS':>5} {'UAS':>5} "
        f"{'Hadir':>5} {'NA':>7} {'Huruf':<15} {'Ket':<11}"
    )
    print("-" * 80)

    for student in student_list:
        npm, name, assignment, midterm, final_exam, attendance = student
        final_score = calculate_final_score(assignment, midterm, final_exam)
        _, display_grade, status = determine_grade(final_score, attendance)
        print(
            f"{npm:<9} {name:<14} {assignment:>5} {midterm:>5} {final_exam:>5} "
            f"{attendance:>5} {final_score:>7.2f} {display_grade:<15} {status:<11}"
        )

    print("-" * 80)


def add_student(students):
    """Add a new student with full input validation and save to .txt."""
    print("\n--- Tambah Mahasiswa ---")
    npm = get_valid_npm(students)
    name = get_non_empty_text("Masukkan Nama: ")
    assignment = get_valid_number("Masukkan Nilai Tugas (0-100): ", 0, 100)
    midterm = get_valid_number("Masukkan Nilai UTS (0-100): ", 0, 100)
    final_exam = get_valid_number("Masukkan Nilai UAS (0-100): ", 0, 100)
    attendance = get_valid_number(f"Masukkan Kehadiran (0-{TOTAL_MEETINGS}): ", 0, TOTAL_MEETINGS)

    students.append([npm, name, assignment, midterm, final_exam, attendance])
    save_students(DATA_FILE, students)
    print(f"Mahasiswa {name} ({npm}) berhasil ditambahkan.")


def update_student_score(students):
    """Update a specific score or attendance component for an existing student."""
    if not students:
        print("\nData mahasiswa masih kosong.")
        return

    print("\n--- Ubah Nilai Mahasiswa ---")
    npm = input("Masukkan NPM mahasiswa: ").strip()
    index = find_student_index_by_npm(students, npm)
    if index == -1:
        print(f"Mahasiswa dengan NPM {npm} tidak ditemukan.")
        return

    student = students[index]
    print(f"Mahasiswa ditemukan: {student[1]} ({student[0]})")
    print("Pilih komponen yang ingin diubah:")
    print("1. Tugas")
    print("2. UTS")
    print("3. UAS")
    print("4. Kehadiran")
    choice = get_valid_number("Pilihan (1-4): ", 1, 4)

    if choice == 1:
        student[2] = get_valid_number("Nilai Tugas baru (0-100): ", 0, 100)
    elif choice == 2:
        student[3] = get_valid_number("Nilai UTS baru (0-100): ", 0, 100)
    elif choice == 3:
        student[4] = get_valid_number("Nilai UAS baru (0-100): ", 0, 100)
    else:
        student[5] = get_valid_number(f"Kehadiran baru (0-{TOTAL_MEETINGS}): ", 0, TOTAL_MEETINGS)

    save_students(DATA_FILE, students)
    print(f"Data nilai {student[1]} berhasil diperbarui.")


def search_students(students):
    """Search students by NPM or partial name (case-insensitive)."""
    if not students:
        print("\nData mahasiswa masih kosong.")
        return

    print("\n--- Cari Mahasiswa ---")
    keyword = get_non_empty_text("Masukkan NPM atau kata kunci nama: ").lower()
    matches = []
    for student in students:
        if keyword in student[0].lower() or keyword in student[1].lower():
            matches.append(student)

    if not matches:
        print("Mahasiswa tidak ditemukan.")
    else:
        display_student_table(matches)


def show_class_statistics(students):
    """Compute and display class statistics and grade distribution."""
    print("\n--- Statistik Kelas ---")
    if not students:
        print("Data mahasiswa masih kosong. Statistik tidak dapat dihitung.")
        return

    # Reset grade_count setiap kali statistik dibuka agar tidak menumpuk
    for i in range(len(grade_count)):
        grade_count[i] = 0

    total_score = 0.0
    pass_count = 0
    fail_count = 0

    first_score = calculate_final_score(students[0][2], students[0][3], students[0][4])
    highest_score = first_score
    highest_name = students[0][1]
    lowest_score = first_score
    lowest_name = students[0][1]

    for student in students:
        _, name, assignment, midterm, final_exam, attendance = student
        final_score = calculate_final_score(assignment, midterm, final_exam)
        base_grade, _, status = determine_grade(final_score, attendance)

        total_score += final_score
        if final_score > highest_score:
            highest_score = final_score
            highest_name = name
        if final_score < lowest_score:
            lowest_score = final_score
            lowest_name = name

        if status == "LULUS":
            pass_count += 1
        else:
            fail_count += 1

        for idx, g_name in enumerate(grade_names):
            if g_name == base_grade:
                grade_count[idx] += 1
                break

    average_score = round(total_score / len(students), 2)

    distribution_parts = []
    for idx, g_name in enumerate(grade_names):
        if grade_count[idx] > 0:
            distribution_parts.append(f"{g_name}={grade_count[idx]}")

    print(f"Jumlah mahasiswa : {len(students)}")
    print(f"Rata-rata kelas  : {average_score:.2f}")
    print(f"Tertinggi        : {highest_name} ({highest_score:.2f})")
    print(f"Terendah         : {lowest_name} ({lowest_score:.2f})")
    print(f"Lulus            : {pass_count}")
    print(f"Tidak lulus      : {fail_count}")
    print(f"Distribusi       : {' '.join(distribution_parts)}")


def show_top_three(students):
    """Display top 3 eligible students using loops without sort() or sorted()."""
    print("\n--- PERINGKAT 3 BESAR ---")
    if not students:
        print("Data mahasiswa masih kosong.")
        return

    # Cari nilai tertinggi 3 kali tanpa sort(); skip yang hadir < 11
    selected_indices = []
    for rank in range(1, 4):
        best_index = -1
        best_score = -1.0

        for idx, student in enumerate(students):
            if idx in selected_indices:
                continue
            if student[5] < MIN_ATTENDANCE:
                continue

            score = calculate_final_score(student[2], student[3], student[4])
            if score > best_score:
                best_score = score
                best_index = idx

        if best_index == -1:
            break

        selected_indices.append(best_index)
        print(f"{rank}. {students[best_index][1]:<12} {best_score:.2f}")

    if not selected_indices:
        print("Tidak ada mahasiswa yang memenuhi syarat kehadiran untuk peringkat.")


def delete_student(students):
    """Bonus feature: delete a student record by NPM with confirmation."""
    if not students:
        print("\nData mahasiswa masih kosong.")
        return

    print("\n--- Hapus Mahasiswa ---")
    npm = input("Masukkan NPM mahasiswa yang akan dihapus: ").strip()
    index = find_student_index_by_npm(students, npm)
    if index == -1:
        print(f"Mahasiswa dengan NPM {npm} tidak ditemukan.")
        return

    student = students[index]
    confirm = input(f"Yakin ingin menghapus {student[1]} ({student[0]})? (y/n): ").strip().lower()
    if confirm == "y":
        students.pop(index)
        save_students(DATA_FILE, students)
        print(f"Mahasiswa {student[1]} ({student[0]}) berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


# === 6. PROGRAM UTAMA ===
def main():
    """Main program loop."""
    students = load_students(DATA_FILE)

    while True:
        show_menu()
        choice = get_valid_number("Pilih menu (0-7): ", 0, 7)

        if choice == 1:
            display_student_table(students)
        elif choice == 2:
            add_student(students)
        elif choice == 3:
            update_student_score(students)
        elif choice == 4:
            search_students(students)
        elif choice == 5:
            show_class_statistics(students)
        elif choice == 6:
            show_top_three(students)
        elif choice == 7:
            delete_student(students)
        elif choice == 0:
            save_students(DATA_FILE, students)
            print("Data disimpan. Terima kasih telah menggunakan program!")
            break


main()
