fn main() {
    let mut kekse = 10;
    let pro_tag = 3;
    let mut tag = 1;
    while kekse >= pro_tag {
        kekse -= pro_tag;
        println!("Tag {tag}: noch {kekse} übrig");
        tag += 1;
    }
    println!(
        "Options Kekse fürs Wochenende: {}",
        kekse
    );
}
