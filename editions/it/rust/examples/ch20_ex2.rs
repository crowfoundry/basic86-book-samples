fn main() {
    let mut interno = 0;
    for _riga in 0..3 {
        for _colonna in 0..5 {
            interno += 1;
        }
    }
    println!(
        "Il blocco interno ha girato {interno} volte."
    );
}
