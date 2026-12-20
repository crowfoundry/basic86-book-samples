fn ar_jamnt(n: i32) -> bool {
    n % 2 == 0
}

fn ar_helg(dag: i32) -> bool {
    dag == 6 || dag == 7
}

fn main() {
    println!("{} {}", ar_jamnt(86), ar_jamnt(87));
    for dag in 5..=7 {
        if ar_helg(dag) {
            println!("Dag {dag}: lång promenad");
        } else {
            println!("Dag {dag}: skolan först");
        }
    }
}
