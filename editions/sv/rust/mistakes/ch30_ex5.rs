fn main() {
    let mut lapp = String::from("Ta med");
    let oskar_skriver = &mut lapp;
    let laura_skriver = &mut lapp;
    oskar_skriver.push_str(" kex");
    laura_skriver.push_str(" en boll");
}
