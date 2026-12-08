%global __cargo_skip_build 0

Name:           starship
Version:        1.28.0
Release:        1
Summary:        Minimal, blazing-fast, and infinitely customizable prompt for any shell
License:        ISC
Group:          Shells
URL:            https://starship.rs
Source0:        https://github.com/starship/starship/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.xz
Source2:        starship.toml
BuildRequires:  rust-packaging
# Required by the upstream test suite in %%check
BuildRequires:  git-core
BuildRequires:  timezone
Recommends:     fonts-ttf-nerd-hack

%description
Starship is the minimal, blazing-fast, and infinitely customizable prompt for
any shell. It shows the information you need while working, while staying
sleek and out of the way.

%package bash-completion
Summary:        Bash completion for %{name}
Requires:       %{name} = %{version}-%{release}
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command line completion support for %{name}.

%package fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{version}-%{release}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
Fish command line completion support for %{name}.

%package zsh-completion
Summary:        Zsh completion for %{name}
Requires:       %{name} = %{version}-%{release}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
Zsh command line completion support for %{name}.

%prep
%autosetup -p1 -a1
%cargo_prep -v vendor

%build
%cargo_build

###  cargo test doubles the compile time.
###  skip test on abf, only run locally
#%check
#_starship_testhome="$(mktemp -d)"
#CARGO_HOME=.cargo RUSTFLAGS='%{build_rustflags}' HOME="$_starship_testhome" TERM=xterm-256color %{_bindir}/cargo test %{?_smp_mflags} --offline --frozen
#rm -rf "$_starship_testhome"

%install
install -D -m 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -D -m 0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/%{name}/%{name}.toml
install -d %{buildroot}%{_datadir}/bash-completion/completions \
           %{buildroot}%{_datadir}/fish/vendor_completions.d \
           %{buildroot}%{_datadir}/zsh/site-functions
./target/release/%{name} completions bash > %{buildroot}%{_datadir}/bash-completion/completions/%{name}
./target/release/%{name} completions fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/%{name}.fish
./target/release/%{name} completions zsh  > %{buildroot}%{_datadir}/zsh/site-functions/_%{name}

%files
%license LICENSE
%doc README.md
%config(noreplace) %{_sysconfdir}/%{name}/%{name}.toml
%{_bindir}/%{name}

%files bash-completion
%{_datadir}/bash-completion/completions/%{name}

%files fish-completion
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/%{name}.fish

%files zsh-completion
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_%{name}
