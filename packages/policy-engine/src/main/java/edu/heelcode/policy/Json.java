package edu.heelcode.policy;

import com.fasterxml.jackson.annotation.JacksonAnnotationsInside;
import com.fasterxml.jackson.annotation.JacksonInject;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.core.JsonParser;
import com.fasterxml.jackson.databind.BeanProperty;
import com.fasterxml.jackson.databind.DeserializationContext;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.InjectableValues;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.introspect.AnnotatedMember;
import com.fasterxml.jackson.databind.introspect.AnnotatedParameter;
import com.fasterxml.jackson.databind.introspect.JacksonAnnotationIntrospector;
import java.io.IOException;
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.List;

public final class Json {
  /**
   * Marks a record field added after data was saved. The mapper fails on any missing or null
   * property, which would make every older file unreadable; a marked field instead reads as its
   * empty value ("", an empty list, 0) when absent, and its empty value is never written. Older
   * files therefore still load and re-serialize byte for byte, which policy digests depend on. An
   * explicit null is still rejected.
   */
  @Retention(RetentionPolicy.RUNTIME)
  @Target({ElementType.FIELD, ElementType.METHOD, ElementType.PARAMETER, ElementType.RECORD_COMPONENT})
  @JacksonAnnotationsInside
  @JsonInclude(JsonInclude.Include.NON_DEFAULT)
  public @interface Optional {}

  public static final ObjectMapper MAPPER =
      new ObjectMapper()
          .setAnnotationIntrospector(new Absent())
          .setInjectableValues(new Empty())
          .enable(JsonParser.Feature.STRICT_DUPLICATE_DETECTION)
          .enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS)
          .enable(DeserializationFeature.FAIL_ON_MISSING_CREATOR_PROPERTIES)
          .enable(DeserializationFeature.FAIL_ON_NULL_FOR_PRIMITIVES)
          .enable(DeserializationFeature.FAIL_ON_NULL_CREATOR_PROPERTIES);

  /** Gives each constructor parameter marked {@link Optional} its own injection id. */
  private static final class Absent extends JacksonAnnotationIntrospector {
    @Override
    public JacksonInject.Value findInjectableValue(AnnotatedMember member) {
      if (member instanceof AnnotatedParameter parameter && parameter.hasAnnotation(Optional.class))
        return JacksonInject.Value.construct(
            "absent:" + parameter.getOwner().getName() + "#" + parameter.getIndex(), Boolean.TRUE);
      return super.findInjectableValue(member);
    }
  }

  /** The value an absent {@link Optional} field reads as. */
  private static final class Empty extends InjectableValues {
    @Override
    public Object findInjectableValue(
        Object id, DeserializationContext context, BeanProperty property, Object instance) {
      var type = property.getType().getRawClass();
      if (type == String.class) return "";
      if (List.class.isAssignableFrom(type)) return List.of();
      if (type == int.class) return 0;
      throw new IllegalStateException("No empty value for optional field " + id);
    }
  }

  public static <T> T read(Path path, Class<T> type) throws IOException {
    return MAPPER.readValue(Files.readString(path), type);
  }

  public static void write(Path path, Object value) throws IOException {
    Files.createDirectories(path.toAbsolutePath().getParent());
    var temp = Files.createTempFile(path.toAbsolutePath().getParent(), ".policy-", ".tmp");
    try {
      Files.writeString(
          temp, MAPPER.writerWithDefaultPrettyPrinter().writeValueAsString(value) + "\n");
      Files.move(temp, path, StandardCopyOption.ATOMIC_MOVE, StandardCopyOption.REPLACE_EXISTING);
    } finally {
      Files.deleteIfExists(temp);
    }
  }
}
