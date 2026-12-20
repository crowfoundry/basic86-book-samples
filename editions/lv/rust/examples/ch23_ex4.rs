fn main() {
    let punkti = 73;
    let atzime = match punkti {
        90..=100 => 'T',
        75..=89 => 'L',
        50..=74 => 'V',
        0..=49 => 'N',
        _ => '?',
    };
    println!("{punkti} punkti: vērtējums {atzime}");
}
