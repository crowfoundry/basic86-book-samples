fn main() {
    let mut para_skaitli = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            para_skaitli += 1;
        }
    }
    println!(
        "Pāra skaitļi no 1 līdz 20: {para_skaitli}"
    );
}
