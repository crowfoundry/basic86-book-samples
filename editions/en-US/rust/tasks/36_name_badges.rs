// TASK: Name badges
// POINTS: 20
// BOOK: 28
// GOAL: badge() takes a name and gives back a badge. Make badges for Laura and
// Oskar, still print Laura's name afterwards, then hand Oskar's badge to
// a new owner called keeper.
// EXPECT:
// *** Laura ***
// *** Oskar ***
// Laura's name is still here: Laura
// Kept by the club: *** Oskar ***
// END
fn badge(name: String) -> String {
    let mut card = String::from("*** ");
    card.push_str(&name);
    card.push_str(" ***");
    card
}

fn main() {
    let first = String::from("Laura");
    let card1 = badge(first);
    println!("{card1}");
    // TODO: print Laura's name here too (badge() took it: give it a clone),
    // then Oskar's badge, and its new owner.
}
