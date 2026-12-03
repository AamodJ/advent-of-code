{
  nixpkgs ? import <nixpkgs> { },
}:
with nixpkgs;
mkShell {
  packages = with nixpkgs; [
    nodejs
    python3
    python3Packages.ipython
    python3Packages.pip
  ];
}
