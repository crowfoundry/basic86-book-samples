fn ist_gerade(n: i32) -> bool {
    n % 2 == 0
}

fn ist_wochenende(tag: i32) -> bool {
    tag == 6 || tag == 7
}

fn main() {
    println!("{} {}", ist_gerade(86), ist_gerade(87));
    for tag in 5..=7 {
        if ist_wochenende(tag) {
            println!("Tag {tag}: lange Gassirunde");
        } else {
            println!("Tag {tag}: erst mal Schule");
        }
    }
}
