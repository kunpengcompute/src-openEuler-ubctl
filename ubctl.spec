%bcond_with asan

Summary: UnifiedBus device query tool
Name: ubctl
Version: 1.10.0
Release: 1%{?dist}
License: MIT
URL: https://atomgit.com/openeuler/ubctl
# Upstream tag 1.10.0 resolves to a29c5f8aaa423c622b4667353ae25b8d640b479e.
# commit=a29c5f8aaa423c622b4667353ae25b8d640b479e
# git archive --format=tar --prefix=ubctl-1.10.0/ "$commit" | gzip -n > ubctl-1.10.0.tar.gz
Source0: %{name}-%{version}.tar.gz

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: make
BuildRequires: perl-Pod-Perldoc
ExclusiveArch: aarch64

%description
This implementation provides ubctl sending and reception.

%prep
%setup -q -n %{name}-%{version}

%build
%set_build_flags
export CFLAGS="${CFLAGS} -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=2 -fPIE"
export CXXFLAGS="${CXXFLAGS} -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=2 -fPIE"
export LDFLAGS="${LDFLAGS} -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack"
%if %{with asan}
export CFLAGS="${CFLAGS} -fsanitize=address -fno-omit-frame-pointer"
export CXXFLAGS="${CXXFLAGS} -fsanitize=address -fno-omit-frame-pointer"
export LDFLAGS="${LDFLAGS} -fsanitize=address"
%endif

cmake -S . -B build \
      -DCMAKE_INSTALL_PREFIX=%{_prefix} \
      -DCMAKE_BUILD_TYPE=RelWithDebInfo \
      -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
      -DCMAKE_EXE_LINKER_FLAGS="${LDFLAGS} -pie" \
      -DCMAKE_SHARED_LINKER_FLAGS="${LDFLAGS}"

cmake --build build -- %{?_smp_mflags}

%install
DESTDIR=%{buildroot} cmake --install build
install -d -m 0755 %{buildroot}%{_mandir}/man8
pod2man --name=ubctl \
        --section=8 \
        --release="%{name} %{version}" \
        --date="2026-07-22" \
        doc/ubctl.pod %{buildroot}%{_mandir}/man8/ubctl.8

%files
%{_bindir}/ubctl
%{_mandir}/man8/ubctl.8*
%doc README.md README.en.md
%license LICENSE

%changelog
* Thu Nov 26 2026 zhangxinghao <zhangxinghao@kunlunit.com> - 1.10.0-1
- Initial package.
