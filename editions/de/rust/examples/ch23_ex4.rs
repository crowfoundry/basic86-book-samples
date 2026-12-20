fn main() {
    let punkte = 73;
    let schulnote = match punkte {
        90..=100 => '1',
        75..=89 => '2',
        50..=74 => '3',
        0..=49 => '5',
        _ => '?',
    };
    println!("{punkte} Punkte: Note {schulnote}");
}
