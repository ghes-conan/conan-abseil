#!/usr/bin/env python
# -*- coding: utf-8 -*-

from conans import ConanFile, CMake
# from conans import tools


class AbseilConan(ConanFile):
    name = "abseil"
    version = "1.0.0"
    url = "https://github.com/bincrafters/conan-abseil"
    homepage = "https://github.com/abseil/abseil-cpp"
    author = "Bincrafters <bincrafters@gmail.com>"
    description = "Abseil Common Libraries (C++) from Google"
    license = "Apache-2.0"
    exports = ["LICENSE.md", "CMakeLists.txt"]
    generators = "cmake"
    settings = "os", "arch", "compiler", "build_type"
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    def source(self):
        # live at the head!
        self.run("git clone https://github.com/abseil/abseil-cpp")

    def _configure_cmake(self):
        cmake = CMake(self)
        cmake.definitions["BUILD_TESTING"] = False
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True
        cmake.definitions["ABSL_ENABLE_INSTALL"] = "ON"
        cmake.configure()
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build()

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        # libs = tools.collect_libs(self)
        # for lib in libs:
        #     print(lib)
        self.cpp_info.libs = [
            "absl_flags_parse",
            "absl_flags_usage",
            "absl_flags",
            "absl_flags_internal",
            # "absl_flags_registry",
            "absl_flags_config",
            "absl_flags_marshalling",
            "absl_raw_hash_set",
            "absl_hashtablez_sampler",
            "absl_synchronization",
            "absl_time",
            "absl_civil_time",
            "absl_time_zone",
            "absl_failure_signal_handler",
            "absl_examine_stack",
            "absl_symbolize",
            "absl_str_format_internal",
            "absl_graphcycles_internal",
            "absl_stacktrace",
            "absl_malloc_internal",
            "absl_demangle_internal",
            "absl_debugging_internal",
            "absl_hash",
            "absl_strings",
            "absl_strings_internal",
            "absl_bad_variant_access",
            "absl_throw_delegate",
            "absl_city",
            "absl_base",
            # "absl_dynamic_annotations",
            "absl_bad_any_cast_impl",
            "absl_scoped_set_env",
            "absl_bad_optional_access",
            "absl_spinlock_wait",
            "absl_leak_check",
            "absl_leak_check_disable",
            "absl_int128",
            "absl_raw_logging_internal"
        ]
        if self.settings.os == "Linux":
            self.cpp_info.system_libs.append("pthread")
        self.cpp_info.names["cmake_find_package"] = "absl"
        self.cpp_info.names["cmake_find_package_multi"] = "absl"
