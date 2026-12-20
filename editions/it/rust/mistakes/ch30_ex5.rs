fn main() {
    let mut nota = String::from("Porta");
    let oskar_scrive = &mut nota;
    let laura_scrive = &mut nota;
    oskar_scrive.push_str(" i biscotti");
    laura_scrive.push_str(" una palla");
}
