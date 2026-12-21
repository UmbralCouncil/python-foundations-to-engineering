{
  description = "Python: Foundations to Engineering — M01 development build";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";
  inputs.microvm = {
    url = "github:astro/microvm.nix";
    inputs.nixpkgs.follows = "nixpkgs";
  };
  outputs = { self, nixpkgs, microvm, ... }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      each = nixpkgs.lib.genAttrs systems;
    in {
      nixosConfigurations = each (system: nixpkgs.lib.nixosSystem {
        inherit system;
        modules = [ microvm.nixosModules.microvm ({ pkgs, ... }: {
          system.stateVersion = "26.11";
          networking.hostName = "python-pilot";
          networking.useDHCP = false;
          boot.consoleLogLevel = 0;
          boot.kernelParams = [ "quiet" "systemd.show_status=false" ];
          users.users.student = {
            isNormalUser = true;
            password = "";
            home = "/home/student";
            shell = pkgs.zsh;
          };
          services.getty.autologinUser = "student";
          security.sudo.enable = false;
          programs.zsh.enable = true;
          programs.starship = {
            enable = true;
            enableBashIntegration = false;
            settings = {
              add_newline = false;
              format = "$username$hostname $directory$git_branch$python $character";
              username = { show_always = true; format = "[$user]($style)"; style_user = "bold purple"; };
              hostname = { ssh_only = false; format = "[@$hostname]($style)"; style = "bold cyan"; };
              directory = { format = "[󰉋 $path]($style)"; style = "bold blue"; truncation_length = 3; };
              git_branch = { format = " [ $branch]($style)"; style = "bold purple"; };
              python = { format = " [󰌠 $version]($style)"; style = "bold yellow"; };
              character = { success_symbol = "[❯](bold green)"; error_symbol = "[❯](bold red)"; };
            };
          };
          environment.systemPackages = with pkgs; [ python314 nano less coreutils bashInteractive ];
          environment.variables.PAGER = "less";
          systemd.services.pilot-workspace = {
            wantedBy = [ "multi-user.target" ];
            before = [ "getty@tty1.service" "serial-getty@ttyS0.service" ];
            after = [ "home-student.mount" ];
            serviceConfig.Type = "oneshot";
            script = ''
              chown student:users /home/student
              install -d -m 0755 -o student -g users /home/student/work
              if [ ! -e /home/student/.zshrc ]; then
                install -m 0644 -o student -g users /dev/null /home/student/.zshrc
              fi
            '';
          };
          systemd.tmpfiles.rules = [ "L+ /opt/course - - - - ${self.packages.${system}.materials}" ];
          microvm = {
            hypervisor = "qemu";
            qemu = nixpkgs.lib.optionalAttrs (system == "x86_64-linux") { machine = "q35"; };
            vcpu = 2;
            mem = 2048;
            interfaces = [ ];
            shares = [ ];
            socket = "control.socket";
            volumes = [ { image = "student-home.img"; mountPoint = "/home/student"; size = 2048; } ];
          };
        }) ];
      });
      packages = each (system: let pkgs = import nixpkgs { inherit system; }; in {
        materials = pkgs.runCommand "python-pilot-materials" {} ''
          mkdir -p $out
          cp -R ${./lessons} $out/lessons
          cp -R ${./exercises} $out/exercises
          cp -R ${./solutions} $out/solutions
          cp -R ${./tools} $out/tools
          cp -R ${./review} $out/review
          cp ${./assessment.md} $out/assessment.md
          cp ${./assessment-m02.md} $out/assessment-m02.md
          cp ${./assessment-m03.md} $out/assessment-m03.md
        '';
        umbra-course = pkgs.runCommand "python-foundations-to-engineering-0.1.2-dev" {} ''
          mkdir -p $out/bin $out/graders
          cp ${./manifest.json} $out/manifest.json
          cp ${./graders}/*.key $out/graders/
          ln -s ${self.nixosConfigurations.${system}.config.microvm.declaredRunner}/bin/microvm-run $out/bin/microvm-run
        '';
        default = self.packages.${system}.umbra-course;
      });
      checks = each (system: let pkgs = import nixpkgs { inherit system; }; in {
        pilot = pkgs.runCommand "python-pilot-check" { nativeBuildInputs = [ pkgs.python314 ]; } ''
          cp -R ${self} source
          chmod -R u+w source
          cd source
          python3 -m unittest discover -s tests -v
          touch $out
        '';
      });
    };
}
