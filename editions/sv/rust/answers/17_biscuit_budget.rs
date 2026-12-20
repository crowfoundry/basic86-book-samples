fn main() {
    let mut kex = 10;
    let per_dag = 3;
    let mut dag = 1;
    while kex >= per_dag {
        kex -= per_dag;
        println!("Dag {dag}: {kex} kvar");
        dag += 1;
    }
    println!(
        "Option har {} kex kvar till helgen.",
        kex
    );
}
