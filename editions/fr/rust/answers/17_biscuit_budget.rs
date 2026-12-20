fn main() {
    let mut biscuits = 10;
    let par_jour = 3;
    let mut jour = 1;
    while biscuits >= par_jour {
        biscuits -= par_jour;
        println!(
            "Jour {}, biscuits restants : {}",
            jour, biscuits
        );
        jour += 1;
    }
    println!(
        "Biscuits pour Option ce week-end : {}",
        biscuits
    );
}
