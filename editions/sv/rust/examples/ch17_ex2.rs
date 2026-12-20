fn main() {
    let mut dag = 1;
    let mut kex = 10;
    while kex >= 3 {
        kex -= 3;
        println!("Dag {dag}: {kex} kvar");
        dag += 1;
    }
}
