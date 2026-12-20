fn kex_for_dag(dag: i32) -> i32 {
    if dag == 6 || dag == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut vecka = 0;
    for dag in 1..=7 {
        vecka += kex_for_dag(dag);
    }
    println!("Kex på en vecka: {vecka}");
}
