fn main() {
    let mut tag = 1;
    let mut kekse = 10;
    while kekse >= 3 {
        kekse -= 3;
        println!("Tag {tag}: noch {kekse} übrig");
        tag += 1;
    }
}
