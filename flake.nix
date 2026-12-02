{
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
    in
  {
    devShells.${system}.default = pkgs.mkShell {
      buildInputs = with pkgs; [
        python314
      ];

      shellHook = ''
        firefox https://adventofcode.com/2026
      '';
    };
  };
}
